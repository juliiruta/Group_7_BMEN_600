"""Compare regenerated gene-level outputs with the frozen aggregate tables."""
from pathlib import Path
import sys
import numpy as np
import pandas as pd
from statsmodels.stats.multitest import multipletests
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from Validation.paths import analysis_inputs


def main():
    analysis_inputs(ROOT)
    print('PASS: expression structure and six limma comparisons')
    counts = {'Control': (0, 44, 264), 'COC': (31, 83, 194), 'LNG-IUS': (6, 122, 180)}
    for group, expected in counts.items():
        name = f'{group}_ALL_308_Genes_Paired_Statistics_1p25Fold.csv'
        a = pd.read_csv(ROOT/'Generated_Results/07'/name).set_index('Gene', verify_integrity=True).sort_index()
        b = pd.read_csv(ROOT/'Reference_Files/Verified_Paired_Statistics_1p25Fold'/name).set_index('Gene', verify_integrity=True).sort_index()
        assert len(a) == 308
        pd.testing.assert_frame_equal(a, b, check_dtype=False, check_exact=False, rtol=1e-7, atol=1e-10)
        for raw, adjusted in [('P_Value_Paired_Two_Sided','Adjusted_P_Value_BH'), ('P_Value_TOST_Equivalence','Adjusted_P_Value_TOST_BH')]:
            np.testing.assert_allclose(a[adjusted], multipletests(a[raw], method='fdr_bh')[1], rtol=1e-7, atol=1e-10)
        # Difference and equivalence tests answer distinct questions.
        eq = a.Adjusted_P_Value_TOST_BH < .05
        diff = a.Adjusted_P_Value_BH < .05
        assert not (eq & diff).any()
        actual = (int(eq.sum()), int(diff.sum()), int((~eq & ~diff).sum()))
        assert actual == expected, (group, actual, expected)
        print(f'PASS: {group} (equivalent, different, inconclusive) = {actual}')
    print('PASS: all nine aggregate reference tables')


if __name__ == '__main__':
    main()
