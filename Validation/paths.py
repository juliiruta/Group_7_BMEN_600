from pathlib import Path
import numpy as np
import pandas as pd
from statsmodels.stats.multitest import multipletests

def validate_expression(root,tissue,path):
    a=pd.read_csv(path,dtype={'participant_id':'string'})
    meta={'sample_id','participant_id','contraceptive_group','tissue','age','reference_age'}
    assert meta.issubset(a.columns) and len(a.columns)==314
    assert a.sample_id.is_unique and a.participant_id.is_unique
    assert not a[list(meta)].isna().any().any()
    assert a.contraceptive_group.value_counts().to_dict()==({'Control':11,'COC':12,'LNG-IUS':11} if tissue=='Endometrial' else {'Control':12,'COC':14,'LNG-IUS':12})
    assert np.isfinite(a[list(set(a.columns)-meta)].to_numpy(dtype=float)).all()
    assert np.isclose(a.reference_age,{'Endometrial':28.3235294117647,'Cervical':28.0}[tissue]).all()

def analysis_inputs(root):
    dest=root/'Generated_Results/01_Preprocessing'
    for tissue in ['Endometrial','Cervical']:
        validate_expression(root,tissue,dest/f'Individual_ECM_Expression_{tissue}_Age_Adjusted.csv')
    refs=sorted((root/'Reference_Files/Verified_Differential_Expression').glob('*.csv'))
    assert len(refs)==6
    for ref in refs:
        a=pd.read_csv(dest/ref.name).set_index('ECM_gene',verify_integrity=True).sort_index()
        b=pd.read_csv(ref).set_index('ECM_gene',verify_integrity=True).sort_index()
        assert len(a)==308
        cols=['Age_Adjusted_Log2_Difference','P_value','Adjusted_P_value']
        pd.testing.assert_frame_equal(a[cols],b[cols],check_dtype=False,check_exact=False,rtol=1e-7,atol=1e-10)
        np.testing.assert_allclose(a.Adjusted_P_value,multipletests(a.P_value,method='fdr_bh')[1],rtol=1e-7,atol=1e-10)
    return dest
