# CPF and CNPJ validator (Brazil)

Validate a Brazilian CPF (people) or CNPJ (companies) before you ask an identity service about it.

## The problem

Both numbers end in two check digits computed with a weighted modulo 11. Brazilian customers type them with dots, dashes and slashes in every combination, so the useful part is accepting the messy input, rejecting the repeated-digit numbers that pass the maths, and giving a short reason when it fails.

## Quick start

Needs Python 3.8 or newer and nothing else. From the repository folder:

```bash
cd cpf-cnpj-validator-python
python -m unittest discover -s tests
```

## Example

```python
from cpf_cnpj import validate_cpf

result = validate_cpf('529.982.247-25')
print(result)
```

Result:

```json
{
  "valid": true,
  "reason": null,
  "formatted": "529.982.247-25"
}
```

Or from the command line:

```bash
python -m cpf_cnpj '529.982.247-25'
```

## Under the hood

- Removes the dots, dashes and slashes and checks for 11 digits (CPF) or 14 (CNPJ).
- Rejects numbers made of one repeated digit, which satisfy the formula but are not issued.
- CPF: weights 10 down to 2 for the first digit and 11 down to 2 for the second. CNPJ: the 5-4-3-2-9-8-7-6-5-4-3-2 and 6-5-4-3-2-9-8-7-6-5-4-3-2 weights. A remainder under 2 gives 0.
- Formats the result as 000.000.000-00 or 00.000.000/0000-00.

## API

- `validate_cpf(value)`
- `validate_cnpj(value)`

## Known limits

- It checks structure only. Whether the number is active, or belongs to the person in front of you, is a question for the Receita Federal service or an ID check.
- The new alphanumeric CNPJ format that is being phased in is not handled.

## Running the tests

Run `python -m unittest discover -s tests`. The cases in `tests/cases.json` come from published examples where those exist and from hand-checked values otherwise.

## Beyond this repo

After the number is accepted, FaceOnLive's SDKs handle the identity step: reading the document, matching the face and checking liveness.

[FaceOnLive](https://faceonlive.com) · [GitHub](https://github.com/FaceOnLive)

## License

MIT, see [LICENSE](LICENSE).
