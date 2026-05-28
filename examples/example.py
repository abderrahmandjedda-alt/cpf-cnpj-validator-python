import pathlib
import sys

# lets `python examples/example.py` run from a fresh clone, no install needed
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))

from cpf_cnpj import validate_cpf

result = validate_cpf('529.982.247-25')
print(result)
