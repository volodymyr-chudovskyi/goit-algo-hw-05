import timeit

def build_shift_table(pattern):
    """Створює таблицю зсувів для поганого символу."""
    table = {}
    length = len(pattern)
    for i in range(length - 1):
        table[pattern[i]] = length - 1 - i
    return table

def boyer_moore_search(text, pattern):
    shift_table = build_shift_table(pattern)
    n = len(text)
    m = len(pattern)

    if m == 0: return 0

    i = m - 1

    while i < n:
        j = m - 1
        k = i

        while j >= 0 and text[k] == pattern[j]:
            k -= 1
            j -= 1

        if j == -1:
            return k + 1
        else:
            char_shift = shift_table.get(text[i], m)
            i += char_shift
    return -1

def compute_lps(pattern):
    lps = [0] * len(pattern)
    length = 0
    i = 1
    while i < len(pattern):
        if pattern[i] == pattern[length]:
            length += 1
            lps[i] = length
            i += 1
        else:
            if length != 0:
                length = lps[length - 1]
            else:
                lps[i] = 0
                i += 1
    return lps

def kmp_search(text, pattern):
    M = len(pattern)
    N = len(text)
    lps = compute_lps(pattern)
    i = 0
    j = 0
    while i < N:
        if pattern[j] == text[i]:
            i += 1
            j += 1
        if j == M:
            return i - j
        elif i < N and pattern[j] != text[i]:
            if j != 0:
                j = lps[j - 1]
            else:
                i += 1
    return -1

def rabin_karp_search(text, pattern):
    d = 256
    q = 101
    M = len(pattern)
    N = len(text)
    p = 0
    t = 0
    h = 1

    if M == 0: return 0

    for i in range(M - 1):
        h = (h * d) % q

    for i in range(M):
        p = (d * p + ord(pattern[i])) % q
        t = (d * t + ord(text[i])) % q

    for i in range(N - M + 1):
        if p == t:
            if text[i:i+M] == pattern:
                return i

        if i < N - M:
            t = (d * (t - ord(text[i]) * h) + ord(text[i + M])) % q
            if t < 0:
                t = t + q
    return -1

def read_file(filename):
    try:
        with open(filename, 'r', encoding='cp1251') as f:
            return f.read()
    except FileNotFoundError:
        print(f"Помилка: Файл {filename} не знайдено.")
        return ""
    except UnicodeDecodeError:
        try:
            with open(filename, 'r', encoding='utf-8', errors='ignore') as f:
                return f.read()
        except Exception as e:
            print(f"Не вдалося прочитати файл {filename}: {e}")
            return ""

def measure_time(algo, text, pattern):
    timer = timeit.timeit(lambda: algo(text, pattern), number=100)
    return timer

if __name__ == "__main__":
    text1 = read_file("./articles/article-1.txt")
    text2 = read_file("./articles/article-2.txt")

    if text1 and text2:
        patterns = {
            "Стаття 1 (Алгоритми)": {
                "text": text1,
                "real": "алгоритм",
                "fake": "марсохід"
            },
            "Стаття 2 (БД/Реком.)": {
                "text": text2,
                "real": "рекомендаційн",
                "fake": "сніжинка"
            }
        }

        algorithms = [
            ("Boyer-Moore", boyer_moore_search),
            ("KMP", kmp_search),
            ("Rabin-Karp", rabin_karp_search)
        ]

        print(f"{'Text / Pattern Type':<30} | {'Algorithm':<15} | {'Time (sec)':<15}")
        print("-" * 65)

        for name, data in patterns.items():
            for kind in ["real", "fake"]:
                pattern = data[kind]
                full_name = f"{name} - {kind} ('{pattern}')"
                
                print(f"{full_name:<65}")
                
                results = []
                for algo_name, algo_func in algorithms:
                    time_taken = measure_time(algo_func, data['text'], pattern)
                    results.append((algo_name, time_taken))
                    print(f"{'':<30} | {algo_name:<15} | {time_taken:.5f}")
                
                fastest = min(results, key=lambda x: x[1])
                print(f"   >>> Найшвидший: {fastest[0]}")
                print("-" * 65)