def to_base(n, base):
    if n == 0:
        return '0'
    digits = "0123456789ABCDEF"
    result = ""
    while n > 0:
        remainder = n % base
        result = digits[remainder] + result
        n = n // base
    return result

def from_base(s, base):
    s = s.upper().strip()
    digits = "0123456789ABCDEF"
    if not s:
        return 0
    result = 0
    power = 1
    for i in range(len(s) - 1, -1, -1):
        char = s[i]
        if char not in digits[:base]:
            raise ValueError(f"Символ '{char}' недопустим в системе счисления с основанием {base}")
        digit_value = digits.index(char)
        result += digit_value * power
        power *= base
    return result

def convert_number(number_str, from_base_val, to_base_val):
    try:
        if from_base_val < 2 or from_base_val > 16 or to_base_val < 2 or to_base_val > 16:
            return "Основание системы счисления должно быть от 2 до 16"
        if from_base_val != 10:
            decimal_num = from_base(number_str, from_base_val)
        else:
            try:
                decimal_num = int(number_str)
            except ValueError:
                return f"В с.с. 10 число {number_str} не существует."
        if to_base_val == 10:
            return str(decimal_num)
        else:
            return to_base(decimal_num, to_base_val)
    except ValueError as e:
        return str(e)
    except Exception as e:
        return f"Ошибка при преобразовании: {str(e)}"