"""Execute the nine notebooks from the repository root in a Python environment with R installed."""
from pathlib import Path
import subprocess
import sys
import zipfile
import shutil
import nbformat
from nbclient import NotebookClient
ROOT = Path(__file__).resolve().parent


def main():
    raw = ROOT/'Raw_Data'
    raw.mkdir(exist_ok=True)
    for pattern, target in [('*(GENE EXPRES.)*.zip','(GENE EXPRES.) GSE137765.txt'), ('*(PROBE IDs)*.zip','(PROBE IDs) GPL6244-17930.txt')]:
        archives = list((ROOT/'References').glob(pattern))
        assert len(archives) == 1, archives
        with zipfile.ZipFile(archives[0]) as archive:
            entries = [x for x in archive.infolist() if not x.is_dir() and x.filename.endswith('.txt') and not x.filename.startswith('__MACOSX')]
            assert len(entries) == 1
            with archive.open(entries[0]) as source, (raw/target).open('wb') as dest:
                shutil.copyfileobj(source, dest)
    output = ROOT/'Generated_Results'
    output.mkdir(exist_ok=True)
    n = nbformat.read(next((ROOT/'Notebooks').glob('01_*.ipynb')), as_version=4)
    script = output/'run_01.R'
    script.write_text('\n\n'.join(c.source for c in n.cells if c.cell_type == 'code'), encoding='utf-8')
    subprocess.run(['Rscript',str(script)], cwd=ROOT, check=True)
    from Validation.paths import analysis_inputs
    analysis_inputs(ROOT)
    print('PASS: Notebook 01', flush=True)
    executed = output/'Executed_Notebooks'
    executed.mkdir(exist_ok=True)
    for i in range(2,10):
        path = next((ROOT/'Notebooks').glob(f'{i:02d}_*.ipynb'))
        nb = nbformat.read(path, as_version=4)
        NotebookClient(nb, timeout=1800, kernel_name='python3', resources={'metadata': {'path': str(ROOT)}}).execute()
        nbformat.write(nb, executed/path.name)
        print('PASS:', path.name, flush=True)
    subprocess.run([sys.executable, str(ROOT/'Validation/validate_results.py')], cwd=ROOT, check=True)


if __name__ == '__main__':
    main()
