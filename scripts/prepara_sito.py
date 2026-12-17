from pathlib import Path
import shutil
ROOT=Path(__file__).resolve().parents[1]
if __name__=='__main__':
 shutil.rmtree(ROOT/'web',ignore_errors=True)
 shutil.copytree(ROOT/'docs',ROOT/'web')
 print('Copia offline web sincronizzata con docs.')
