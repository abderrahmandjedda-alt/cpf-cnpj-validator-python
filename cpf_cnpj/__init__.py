"""Brazilian CPF and CNPJ validation."""
import re

__all__ = ["validate_cpf", "validate_cnpj"]


def _digits(value):
    return re.sub(r"[.\-/\s]", "", value)


def validate_cpf(value):
    s = _digits(value)
    if not s.isdigit() or len(s) != 11:
        return {"valid": False, "reason": "must be 11 digits"}
    if len(set(s)) == 1:
        return {"valid": False, "reason": "repeated digits are not valid"}
    nums = [int(c) for c in s]
    for pos in (9, 10):
        total = sum(nums[i] * (pos + 1 - i) for i in range(pos))
        check = (total * 10) % 11 % 10
        if nums[pos] != check:
            return {"valid": False, "reason": "check digit %d does not match" % (pos - 8)}
    return {"valid": True, "reason": None, "formatted": f"{s[:3]}.{s[3:6]}.{s[6:9]}-{s[9:]}"}


def validate_cnpj(value):
    s = _digits(value)
    if not s.isdigit() or len(s) != 14:
        return {"valid": False, "reason": "must be 14 digits"}
    if len(set(s)) == 1:
        return {"valid": False, "reason": "repeated digits are not valid"}
    nums = [int(c) for c in s]
    w1 = [5, 4, 3, 2, 9, 8, 7, 6, 5, 4, 3, 2]
    w2 = [6] + w1
    for n, w in ((12, w1), (13, w2)):
        r = sum(nums[i] * w[i] for i in range(n)) % 11
        check = 0 if r < 2 else 11 - r
        if nums[n] != check:
            return {"valid": False, "reason": "check digit %d does not match" % (n - 11)}
    return {"valid": True, "reason": None, "formatted": f"{s[:2]}.{s[2:5]}.{s[5:8]}/{s[8:12]}-{s[12:]}"}
