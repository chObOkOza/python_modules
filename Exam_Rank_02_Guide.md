# 🎯 Exam Rank 02 — Kompletny Przewodnik z Rozwiązaniami

> Na podstawie [alexhiguera/Exam_Rank_02_42_School](https://github.com/alexhiguera/Exam_Rank_02_42_School) — 56/56 ćwiczeń z polskimi wyjaśnieniami.

---

## 📋 Struktura egzaminu

| Level | Liczba | Typ zadań |
|-------|--------|-----------|
| **1** | 12 | Programy (`main` + `write`) |
| **2** | 19 | Programy + Funkcje + Bity |
| **3** | 15 | Programy + Funkcje + Linked listy |
| **4** | 10 | Funkcje (`malloc`, rekurencja, sortowanie) |

---

## 🔑 Fundamenty przed egzaminem

Te 4 funkcje **MUSISZ umieć napisać z pamięci** — pojawiają się jako helpery w dziesiątkach zadań:

```c
// 1. Długość stringu
int ft_strlen(char *str) {
    int len = 0;
    while (str[len]) len++;
    return (len);
}

// 2. String → int
int ft_atoi(char *str) {
    int i = 0, sign = 1, result = 0;
    while (str[i] == ' ' || (str[i] >= 9 && str[i] <= 13)) i++;
    if (str[i] == '-' || str[i] == '+')
        if (str[i++] == '-') sign = -1;
    while (str[i] >= '0' && str[i] <= '9')
        result = result * 10 + (str[i++] - '0');
    return (result * sign);
}

// 3. Wypisz liczbę (rekurencyjnie)
void ft_putnbr(int n) {
    char c;
    if (n >= 10) ft_putnbr(n / 10);
    c = (n % 10) + '0';
    write(1, &c, 1);
}

// 4. Sprawdzenie czy liczba jest pierwsza
int is_prime(int n) {
    int i = 2;
    if (n < 2) return (0);
    while (i * i <= n) {
        if (n % i == 0) return (0);
        i++;
    }
    return (1);
}
```

---

# 📗 LEVEL 1 — 12 ćwiczeń

---

## 1. first_word

### 📝 Treść
Wypisz pierwsze słowo z stringu. Słowo = ciąg znaków ograniczony spacjami/tabami lub początkiem/końcem stringu. Jeśli argc != 1 → tylko `\n`.

### 💡 Jak to rozgryźć
1. **Skip whitespace** — przesuń indeks aż znak nie będzie spacją ani tabem.
2. **Wypisuj aż do spacji/taba/końca** — lecisz dalej i wypisujesz każdy znak.
3. **argc != 2** → tylko `\n`.

**Kluczowa technika:** Dwa while pod rząd — pierwszy skipuje spacje, drugi wypisuje znaki do spacji.

```c
#include <unistd.h>

void first_word(char *str) {
    int i = 0;
    while (str[i] == ' ' || str[i] == '\t')
        i++;
    while (str[i] != ' ' && str[i] != '\t' && str[i] != '\0') {
        write(1, &str[i], 1);
        i++;
    }
}

int main(int argc, char **argv) {
    if (argc == 2)
        first_word(argv[1]);
    write(1, "\n", 1);
    return (0);
}
```

---

## 2. fizzbuzz

### 📝 Treść
Wypisz liczby 1-100. Dla wielokrotności 3 → "fizz", dla 5 → "buzz", dla 3 i 5 → "fizzbuzz". Każda w nowej linii.

### 💡 Jak to rozgryźć
1. Pętla `i = 1; i <= 100; i++`
2. Kolejność warunków ma znaczenie! **Najpierw sprawdź `% 15`** (wspólna wielokrotność), potem `% 3`, potem `% 5`.
3. Potrzebujesz własnego `put_nbr` bo `printf` jest zabronione.

**Pułapka:** Jeśli dasz `% 3` przed `% 15`, to dla 15 wypisze "fizz" zamiast "fizzbuzz"!

```c
#include <unistd.h>

void put_nbr(int n) {
    char *dec = "0123456789";
    if (n > 9)
        put_nbr(n / 10);
    write(1, &dec[n % 10], 1);
}

int main(void) {
    int i = 1;
    while (i <= 100) {
        if (i % 15 == 0)
            write(1, "fizzbuzz", 8);
        else if (i % 3 == 0)
            write(1, "fizz", 4);
        else if (i % 5 == 0)
            write(1, "buzz", 4);
        else
            put_nbr(i);
        write(1, "\n", 1);
        i++;
    }
    return (0);
}
```

---

## 3. ft_putstr

### 📝 Treść
Funkcja `void ft_putstr(char *str)` — wypisuje string znak po znaku przez `write`.

### 💡 Jak to rozgryźć
Najprostsza funkcja ever. Iterujesz przez string i wołasz `write(1, &str[i], 1)`.

```c
#include <unistd.h>

void ft_putstr(char *str) {
    int i = 0;
    while (str[i] != '\0') {
        write(1, &str[i], 1);
        i++;
    }
}
```

---

## 4. ft_strcpy

### 📝 Treść
Funkcja `char *ft_strcpy(char *s1, char *s2)` — kopiuje s2 do s1 i zwraca s1.

### 💡 Jak to rozgryźć
Klasyk z C. Kopiujesz znak po znaku, na końcu dodajesz `\0`.

**Idiomatyczne C:** Można to zrobić w jednej linii w while: `while ((s1[i] = s2[i])) i++;`

```c
char *ft_strcpy(char *s1, char *s2) {
    int i = 0;
    while (s2[i] != '\0') {
        s1[i] = s2[i];
        i++;
    }
    s1[i] = '\0';
    return (s1);
}
```

---

## 5. ft_strlen

### 📝 Treść
Funkcja `int ft_strlen(char *str)` — zwraca długość stringu (bez `\0`).

### 💡 Jak to rozgryźć
Liczysz znaki aż trafisz na `\0`.

```c
int ft_strlen(char *str) {
    int len = 0;
    while (str[len] != '\0')
        len++;
    return (len);
}
```

---

## 6. ft_swap

### 📝 Treść
Funkcja `void ft_swap(int *a, int *b)` — zamienia wartości dwóch intów miejscami.

### 💡 Jak to rozgryźć
Potrzebujesz **zmiennej tymczasowej**. `*a` to dereferencja wskaźnika — bierzesz WARTOŚĆ spod adresu.

```c
void ft_swap(int *a, int *b) {
    int temp;
    temp = *a;
    *a = *b;
    *b = temp;
}
```

---

## 7. repeat_alpha

### 📝 Treść
Powtórz każdą literę tyle razy, jaka jest jej pozycja w alfabecie (a=1, b=2, ...). Wielkość liter bez zmian. Inne znaki wypisz raz.

### 💡 Jak to rozgryźć
- **Pozycja litery w alfabecie:** `c - 'a' + 1` (dla małych) lub `c - 'A' + 1` (dla wielkich)
- **Powtarzanie:** pętla `while (count--) write(...)`

```c
#include <unistd.h>

int main(int argc, char **argv) {
    int i = 0;
    int count;

    if (argc == 2) {
        while (argv[1][i]) {
            if (argv[1][i] >= 'a' && argv[1][i] <= 'z')
                count = argv[1][i] - 'a' + 1;
            else if (argv[1][i] >= 'A' && argv[1][i] <= 'Z')
                count = argv[1][i] - 'A' + 1;
            else
                count = 1;
            while (count--)
                write(1, &argv[1][i], 1);
            i++;
        }
    }
    write(1, "\n", 1);
    return (0);
}
```

---

## 8. rev_print

### 📝 Treść
Wypisz string od tyłu.

### 💡 Jak to rozgryźć
1. Znajdź koniec stringu: `while (str[len]) len++;`
2. Cofaj się: `while (len--) write(1, &str[len], 1);`

```c
#include <unistd.h>

int main(int argc, char **argv) {
    int len = 0;

    if (argc == 2) {
        while (argv[1][len])
            len++;
        while (len--)
            write(1, &argv[1][len], 1);
    }
    write(1, "\n", 1);
    return (0);
}
```

---

## 9. rot_13

### 📝 Treść
ROT13 — przesuń każdą literę o 13 pozycji w alfabecie. Litery zawijają się (po 'z' wraca do 'a').

### 💡 Jak to rozgryźć
- **Formuła z modulo**: `((c - 'a' + 13) % 26) + 'a'`
- Dzięki `% 26` zawijanie dzieje się automatycznie.
- Dla ROT13 możesz też po prostu sprawdzić `c <= 'm'` vs `c > 'm'` — ale formuła z modulo jest uniwersalna.

```c
#include <unistd.h>

int main(int argc, char **argv) {
    int i = 0;

    if (argc == 2) {
        while (argv[1][i]) {
            if (argv[1][i] >= 'a' && argv[1][i] <= 'z')
                argv[1][i] = (argv[1][i] - 'a' + 13) % 26 + 'a';
            else if (argv[1][i] >= 'A' && argv[1][i] <= 'Z')
                argv[1][i] = (argv[1][i] - 'A' + 13) % 26 + 'A';
            write(1, &argv[1][i], 1);
            i++;
        }
    }
    write(1, "\n", 1);
    return (0);
}
```

---

## 10. rotone

### 📝 Treść
Przesuń każdą literę o 1 w alfabecie. 'z' → 'a', 'Z' → 'A'.

### 💡 Jak to rozgryźć
Ta sama formuła co ROT13, tylko z +1: `((c - 'a' + 1) % 26) + 'a'`

```c
#include <unistd.h>

int main(int argc, char **argv) {
    int i = 0;
    char c;

    if (argc == 2) {
        while (argv[1][i]) {
            if (argv[1][i] >= 'a' && argv[1][i] <= 'z')
                c = (argv[1][i] - 'a' + 1) % 26 + 'a';
            else if (argv[1][i] >= 'A' && argv[1][i] <= 'Z')
                c = (argv[1][i] - 'A' + 1) % 26 + 'A';
            else
                c = argv[1][i];
            write(1, &c, 1);
            i++;
        }
    }
    write(1, "\n", 1);
    return (0);
}
```

---

## 11. search_and_replace

### 📝 Treść
Program z 3 argumentami. W pierwszym stringu zamień każde wystąpienie `argv[2][0]` na `argv[3][0]`. Argv[2] i argv[3] muszą być **pojedynczymi znakami**.

### 💡 Jak to rozgryźć
- Sprawdzenie: `argv[2][0] && !argv[2][1]` — pierwszy znak istnieje, drugi to `\0` = pojedynczy znak.
- Iterujesz po argv[1], jeśli znak == search → wypisz replace, w przeciwnym razie wypisz oryginał.

```c
#include <unistd.h>

int main(int argc, char **argv) {
    int i = 0;

    if (argc == 4 && argv[2][0] && !argv[2][1] && argv[3][0] && !argv[3][1]) {
        while (argv[1][i]) {
            if (argv[1][i] == argv[2][0])
                write(1, &argv[3][0], 1);
            else
                write(1, &argv[1][i], 1);
            i++;
        }
    }
    write(1, "\n", 1);
    return (0);
}
```

---

## 12. ulstr

### 📝 Treść
Zamień wielkie litery na małe i odwrotnie (toggle case). Inne znaki bez zmian.

### 💡 Jak to rozgryźć
- Wielka → mała: `c += 32`
- Mała → wielka: `c -= 32`
- Różnica między 'A' a 'a' w ASCII to 32.

```c
#include <unistd.h>

int main(int argc, char **argv) {
    int i = 0;

    if (argc == 2) {
        while (argv[1][i]) {
            if (argv[1][i] >= 'A' && argv[1][i] <= 'Z')
                argv[1][i] += 32;
            else if (argv[1][i] >= 'a' && argv[1][i] <= 'z')
                argv[1][i] -= 32;
            write(1, &argv[1][i], 1);
            i++;
        }
    }
    write(1, "\n", 1);
    return (0);
}
```

---

# 📘 LEVEL 2 — 19 ćwiczeń

---

## 13. alpha_mirror

### 📝 Treść
Odbicie lustrzane: 'a' → 'z', 'b' → 'y', 'c' → 'x' itd. Wielkie litery tak samo.

### 💡 Jak to rozgryźć
- **Formuła lustra:** `'z' - (c - 'a')` → dla 'a' daje 'z', dla 'b' daje 'y' itd.
- Dla wielkich: `'Z' - (c - 'A')`.

```c
#include <unistd.h>

int main(int argc, char **argv) {
    int i = 0;
    char c;

    if (argc == 2) {
        while (argv[1][i]) {
            if (argv[1][i] >= 'a' && argv[1][i] <= 'z')
                c = 'z' - (argv[1][i] - 'a');
            else if (argv[1][i] >= 'A' && argv[1][i] <= 'Z')
                c = 'Z' - (argv[1][i] - 'A');
            else
                c = argv[1][i];
            write(1, &c, 1);
            i++;
        }
    }
    write(1, "\n", 1);
    return (0);
}
```

---

## 14. camel_to_snake

### 📝 Treść
Konwertuj camelCase na snake_case. Np. "camelToSnake" → "camel_to_snake".

### 💡 Jak to rozgryźć
1. **Policz nową długość** — każde wystąpienie wielkiej litery (poza pierwszą pozycją) dodaje `_`.
2. **Alokuj pamięć** na nowy string.
3. Przy wielkiej literze: wstaw `_`, potem małą wersję litery (`+ 32`).

**Pułapka:** Musisz zrobić `malloc` — to pierwsze ćwiczenie z alokacją pamięci w Level 2!

```c
#include <unistd.h>
#include <stdlib.h>

int snake_len(char *str) {
    int i = 0, len = 0;
    while (str[i]) {
        if (str[i] >= 'A' && str[i] <= 'Z' && i != 0)
            len++;
        len++;
        i++;
    }
    return (len);
}

char *camel_to_snake(char *str) {
    int len = snake_len(str);
    char *snake = malloc(len + 1);
    int i = 0, j = 0;

    while (str[i]) {
        if (str[i] >= 'A' && str[i] <= 'Z') {
            if (i != 0)
                snake[j++] = '_';
            snake[j++] = str[i] + 32;
        } else {
            snake[j++] = str[i];
        }
        i++;
    }
    snake[len] = '\0';
    return (snake);
}

int main(int argc, char **argv) {
    if (argc == 2)
        write(1, camel_to_snake(argv[1]), snake_len(argv[1]));
    write(1, "\n", 1);
    return (0);
}
```

---

## 15. do_op

### 📝 Treść
Kalkulator: `./do_op a op b` gdzie op to `+`, `-`, `*`, `/`, `%`.

### 💡 Jak to rozgryźć
- Potrzebujesz `ft_atoi` i `ft_putnbr` (bo printf jest dozwolony tylko w niektórych wersjach — tu autor użył `printf`, ale bezpieczniej pisać własne).
- Switch/warunki po operatorze.
- Uważaj na dzielenie przez zero (choć testy tego nie sprawdzają).

```c
#include <stdio.h>
#include <stdlib.h>

int main(int argc, char **argv) {
    if (argc == 4) {
        int a = atoi(argv[1]);
        int b = atoi(argv[3]);
        char op = argv[2][0];

        if (op == '+') printf("%d", a + b);
        else if (op == '-') printf("%d", a - b);
        else if (op == '*') printf("%d", a * b);
        else if (op == '/') printf("%d", a / b);
        else if (op == '%') printf("%d", a % b);
    }
    printf("\n");
    return (0);
}
```

---

## 16. ft_atoi

### 📝 Treść
Funkcja `int ft_atoi(const char *str)` — konwersja stringu na int. Obsługa whitespace'ów i znaku minus. Dokładnie jak `atoi()` z mana.

### 💡 Jak to rozgryźć
1. **Skip whitespace:** `' '`, `\t`, `\n`, `\r`, `\f`, `\v`
2. **Znak:** sprawdź `+` lub `-`
3. **Cyfry:** `result = result * 10 + (c - '0')`

```c
int ft_atoi(const char *str) {
    int i = 0, sign = 1, result = 0;

    while (str[i] == ' ' || str[i] == '\t' || str[i] == '\r'
           || str[i] == '\f' || str[i] == '\n' || str[i] == '\v')
        i++;
    if (str[i] == '+' || str[i] == '-') {
        if (str[i] == '-')
            sign = -1;
        i++;
    }
    while (str[i] >= '0' && str[i] <= '9') {
        result = result * 10 + (str[i] - '0');
        i++;
    }
    return (sign * result);
}
```

---

## 17. ft_strcmp

### 📝 Treść
Funkcja `int ft_strcmp(char *s1, char *s2)` — porównuje dwa stringi. Zwraca różnicę pierwszych różnych znaków (lub 0 jeśli identyczne).

### 💡 Jak to rozgryźć
Iterujesz dopóki znaki są takie same i nie trafiłeś na koniec. Potem zwracasz `(unsigned char)s1[i] - (unsigned char)s2[i]`.

```c
int ft_strcmp(char *s1, char *s2) {
    int i = 0;

    while (s1[i] == s2[i] && s1[i] != '\0')
        i++;
    return ((unsigned char)s1[i] - (unsigned char)s2[i]);
}
```

---

## 18. ft_strcspn

### 📝 Treść
Funkcja `size_t ft_strcspn(const char *s, const char *reject)` — zwraca długość początkowego segmentu `s` który NIE zawiera żadnego znaku z `reject`.

### 💡 Jak to rozgryźć
Dla każdego znaku z `s` sprawdź czy jest w `reject`. Jeśli tak → zwróć obecny indeks. Jeśli nie → idź dalej.

```c
#include <stddef.h>

size_t ft_strcspn(const char *s, const char *reject) {
    size_t i = 0, j;

    while (s[i]) {
        j = 0;
        while (reject[j]) {
            if (s[i] == reject[j])
                return (i);
            j++;
        }
        i++;
    }
    return (i);
}
```

---

## 19. ft_strdup

### 📝 Treść
Funkcja `char *ft_strdup(char *src)` — alokuje pamięć i kopiuje string. Zwraca wskaźnik do kopii.

### 💡 Jak to rozgryźć
1. Policz długość
2. `malloc(len + 1)`
3. Kopiuj znaki + `\0` na końcu

```c
#include <stdlib.h>

char *ft_strdup(char *src) {
    int len = 0, i;
    char *dup;

    while (src[len])
        len++;
    dup = malloc(len + 1);
    if (!dup)
        return (NULL);
    i = 0;
    while (src[i]) {
        dup[i] = src[i];
        i++;
    }
    dup[i] = '\0';
    return (dup);
}
```

---

## 20. ft_strpbrk

### 📝 Treść
Funkcja `char *ft_strpbrk(const char *s1, const char *s2)` — znajduje PIERWSZE wystąpienie dowolnego znaku z `s2` w `s1`. Zwraca wskaźnik do niego lub 0.

### 💡 Jak to rozgryźć
Podwójna pętla — zewnętrzna po `s1`, wewnętrzna po `s2`. Pierwsze trafienie → zwróć `&s1[i]`.

```c
char *ft_strpbrk(const char *s1, const char *s2) {
    int i = 0, j;

    while (s1[i]) {
        j = 0;
        while (s2[j]) {
            if (s1[i] == s2[j])
                return ((char *)&s1[i]);
            j++;
        }
        i++;
    }
    return (0);
}
```

---

## 21. ft_strrev

### 📝 Treść
Funkcja `char *ft_strrev(char *str)` — odwraca string w miejscu.

### 💡 Jak to rozgryźć
- Dwa wskaźniki: `i` na początku, `j` na końcu.
- Swap `str[i]` z `str[j]`, przesuwaj `i++`, `j--`.
- Kończysz gdy `i >= j`.

```c
char *ft_strrev(char *str) {
    int i = 0, j = 0;
    char tmp;

    while (str[j])
        j++;
    j--;
    while (i < j) {
        tmp = str[i];
        str[i] = str[j];
        str[j] = tmp;
        i++;
        j--;
    }
    return (str);
}
```

---

## 22. ft_strspn

### 📝 Treść
Funkcja `size_t ft_strspn(const char *s, const char *accept)` — zwraca długość początkowego segmentu `s` który składa się WYŁĄCZNIE ze znaków z `accept`. Przeciwieństwo `strcspn`.

### 💡 Jak to rozgryźć
Dla każdego znaku z `s` sprawdź czy jest w `accept`. Jeśli NIE → zwróć indeks. Jeśli tak → idź dalej.

```c
#include <stddef.h>

size_t ft_strspn(const char *s, const char *accept) {
    size_t i = 0, j;
    int found;

    while (s[i]) {
        j = 0;
        found = 0;
        while (accept[j]) {
            if (s[i] == accept[j])
                found = 1;
            j++;
        }
        if (!found)
            return (i);
        i++;
    }
    return (i);
}
```

---

## 23. is_power_of_2

### 📝 Treść
Funkcja `int is_power_of_2(unsigned int n)` — sprawdza czy `n` jest potęgą dwójki.

### 💡 Jak to rozgryźć
**Dwa podejścia:**
1. **Bitowe (lepsze):** `n > 0 && (n & (n - 1)) == 0` — potęga dwójki ma tylko jeden bit ustawiony. `n & (n-1)` go kasuje.
2. **Pętla:** Dziel przez 2 dopóki parzyste, sprawdź czy zostało 1.

```c
int is_power_of_2(unsigned int n) {
    if (n == 0)
        return (0);
    while (n % 2 == 0)
        n /= 2;
    return (n == 1);
}
```

---

## 24. last_word

### 📝 Treść
Wypisz ostatnie słowo z stringu.

### 💡 Jak to rozgryźć
1. Idź na koniec stringu
2. Skip whitespace od końca → to twój `end`
3. Cofaj się aż do spacji → `start = i + 1`
4. Wypisz od `start` do `end`

```c
#include <unistd.h>

int main(int argc, char **argv) {
    int i, start, end;

    if (argc == 2) {
        i = 0;
        while (argv[1][i])
            i++;
        i--;
        while (i >= 0 && (argv[1][i] == ' ' || argv[1][i] == '\t'))
            i--;
        end = i;
        while (i >= 0 && argv[1][i] != ' ' && argv[1][i] != '\t')
            i--;
        start = i + 1;
        while (start <= end)
            write(1, &argv[1][start++], 1);
    }
    write(1, "\n", 1);
    return (0);
}
```

---

## 25. max

### 📝 Treść
Funkcja `int max(int *tab, unsigned int len)` — zwraca maksymalną wartość z tablicy. Dla len=0 zwraca 0.

### 💡 Jak to rozgryźć
Inicjalizujesz `result = tab[0]`, potem iterujesz i aktualizujesz.

```c
int max(int *tab, unsigned int len) {
    unsigned int i = 1;
    int result;

    if (len == 0)
        return (0);
    result = tab[0];
    while (i < len) {
        if (tab[i] > result)
            result = tab[i];
        i++;
    }
    return (result);
}
```

---

## 26. print_bits

### 📝 Treść
Funkcja `void print_bits(unsigned char octet)` — wypisuje 8 bitów liczby.

### 💡 Jak to rozgryźć
- Bit na pozycji `i`: `(octet >> i) & 1` → daje 0 lub 1.
- Dodaj `'0'` żeby z 0/1 zrobić znak `'0'/'1'`.
- Iteruj od 7 do 0 (najstarszy bit pierwszy).

```c
#include <unistd.h>

void print_bits(unsigned char octet) {
    int i = 8;
    unsigned char bit;

    while (i-- > 0) {
        bit = ((octet >> i) & 1) + '0';
        write(1, &bit, 1);
    }
}
```

---

## 27. reverse_bits

### 📝 Treść
Funkcja `unsigned char reverse_bits(unsigned char octet)` — odwraca kolejność bitów.

### 💡 Jak to rozgryźć
- `octet % 2` daje najmłodszy bit → wrzuć go jako kolejny bit wyniku.
- `octet /= 2` usuwa najmłodszy bit.
- `result = result * 2 + bit` — przesuwa result w lewo i dodaje nowy bit.
- Powtórz 8 razy.

```c
unsigned char reverse_bits(unsigned char octet) {
    unsigned char result = 0;
    int i = 8;

    while (i-- > 0) {
        result = result * 2 + (octet % 2);
        octet /= 2;
    }
    return (result);
}
```

---

## 28. snake_to_camel

### 📝 Treść
Konwertuj snake_case na camelCase. Np. "snake_to_camel" → "snakeToCamel".

### 💡 Jak to rozgryźć
Znajdujesz `_` → skip, następny znak zamieniasz na wielką literę (`-32`).

```c
#include <unistd.h>

int main(int argc, char **argv) {
    int i = 0;

    if (argc == 2) {
        while (argv[1][i]) {
            if (argv[1][i] == '_' && argv[1][i + 1]) {
                char c = argv[1][i + 1] - 32;
                write(1, &c, 1);
                i += 2;
            } else {
                write(1, &argv[1][i], 1);
                i++;
            }
        }
    }
    write(1, "\n", 1);
    return (0);
}
```

---

## 29. swap_bits

### 📝 Treść
Funkcja `unsigned char swap_bits(unsigned char octet)` — zamienia górne 4 bity z dolnymi 4 bitami.

### 💡 Jak to rozgryźć
- `octet >> 4` — przesuwa górne 4 bity na dół
- `octet << 4` — przesuwa dolne 4 bity do góry (8 bitów → overflow gubi nadmiar)
- `|` — składa je razem.

```c
unsigned char swap_bits(unsigned char octet) {
    return (octet >> 4 | octet << 4);
}
```

---

## 30. union (program)

### 📝 Treść
Program z 2 stringami. Wypisz wszystkie unikalne znaki z obu stringów, w kolejności występowania, bez powtórzeń.

### 💡 Jak to rozgryźć
- **Tablica `int seen[256]`** — dla każdego znaku ASCII pamiętasz czy już był wypisany.
- Najpierw przechodzisz po pierwszym stringu, wypisujesz i oznaczasz `seen[c]=1`.
- Potem drugi string — wypisujesz tylko jeśli `!seen[c]`.

**To JEDNO z najczęstszych ćwiczeń na egzaminie!**

```c
#include <unistd.h>

int main(int argc, char **argv) {
    int seen[256] = {0};
    int i;

    if (argc == 3) {
        i = 0;
        while (argv[1][i]) {
            unsigned char c = argv[1][i];
            if (!seen[c]) {
                seen[c] = 1;
                write(1, &argv[1][i], 1);
            }
            i++;
        }
        i = 0;
        while (argv[2][i]) {
            unsigned char c = argv[2][i];
            if (!seen[c]) {
                seen[c] = 1;
                write(1, &argv[2][i], 1);
            }
            i++;
        }
    }
    write(1, "\n", 1);
    return (0);
}
```

---

## 31. wdmatch

### 📝 Treść
Program z 2 stringami. Jeśli da się zbudować s1 z liter s2 (w tej samej kolejności, ale niekoniecznie obok siebie) → wypisz s1. W przeciwnym razie → tylko `\n`.

### 💡 Jak to rozgryźć
**Technika dwóch wskaźników:**
- `i` idzie po s1 (szukasz każdej litery)
- `j` idzie po s2 (dostępne litery)
- Gdy `s1[i] == s2[j]` → `i++` (znalazłeś literę)
- Zawsze `j++`
- Jeśli `s1[i] == '\0'` → sukces, wypisz s1.

```c
#include <unistd.h>

int main(int argc, char **argv) {
    int i = 0, j = 0;

    if (argc == 3) {
        while (argv[1][i] && argv[2][j]) {
            if (argv[1][i] == argv[2][j])
                i++;
            j++;
        }
        if (argv[1][i] == '\0') {
            i = 0;
            while (argv[1][i])
                write(1, &argv[1][i++], 1);
        }
    }
    write(1, "\n", 1);
    return (0);
}
```

---

# 📙 LEVEL 3 — 15 ćwiczeń

---

## 32. add_prime_sum

### 📝 Treść
Program: weź liczbę z argv[1], oblicz sumę wszystkich liczb pierwszych ≤ tej liczby. Jeśli brak argumentu lub niepoprawny → wypisz `0\n`.

### 💡 Jak to rozgryźć
Trzy funkcje w jednym programie:
1. `ft_atoi` — konwersja argv[1] na int
2. `is_prime` — sprawdzenie pierwszości (do `i*i <= n`)
3. `ft_putnbr` — wypisanie wyniku (rekurencyjnie)

```c
#include <unistd.h>

void ft_putnbr(int n) {
    char c;
    if (n >= 10)
        ft_putnbr(n / 10);
    c = n % 10 + '0';
    write(1, &c, 1);
}

int ft_atoi(char *str) {
    int i = 0, nbr = 0;
    while (str[i]) {
        if (str[i] < '0' || str[i] > '9')
            return (-1);
        nbr = nbr * 10 + (str[i] - '0');
        i++;
    }
    return (nbr);
}

int is_prime(int n) {
    int i = 2;
    if (n < 2)
        return (0);
    while (i * i <= n) {
        if (n % i == 0)
            return (0);
        i++;
    }
    return (1);
}

int main(int argc, char **argv) {
    int nbr, sum = 0, i = 2;

    if (argc == 2) {
        nbr = ft_atoi(argv[1]);
        while (i <= nbr) {
            if (is_prime(i))
                sum += i;
            i++;
        }
    }
    ft_putnbr(sum);
    write(1, "\n", 1);
    return (0);
}
```

---

## 33. epur_str

### 📝 Treść
Usuń nadmiarowe spacje — tylko JEDNA spacja między słowami, żadnych na początku ani na końcu.

### 💡 Jak to rozgryźć
- `first` — flaga czy to pierwsze słowo (żeby nie dać spacji przed pierwszym).
- Skip whitespace → jeśli nie pierwsze słowo → wypisz spację → wypisz słowo.

```c
#include <unistd.h>

int main(int argc, char **argv) {
    int i = 0, first = 1;

    if (argc == 2) {
        while (argv[1][i]) {
            while (argv[1][i] == ' ' || argv[1][i] == '\t')
                i++;
            if (argv[1][i] && !first)
                write(1, " ", 1);
            while (argv[1][i] && argv[1][i] != ' ' && argv[1][i] != '\t') {
                write(1, &argv[1][i], 1);
                first = 0;
                i++;
            }
        }
    }
    write(1, "\n", 1);
    return (0);
}
```

---

## 34. expand_str

### 📝 Treść
Zamień każdą spację/tab na **3 spacje** między słowami. Usuń spacje z początku i końca.

### 💡 Jak to rozgryźć
Prawie identyczne jak `epur_str` — tylko zamiast `write(1, " ", 1)` robisz `write(1, "   ", 3)`.

```c
#include <unistd.h>

int main(int argc, char **argv) {
    int i = 0, first = 1;

    if (argc == 2) {
        while (argv[1][i]) {
            while (argv[1][i] == ' ' || argv[1][i] == '\t')
                i++;
            if (argv[1][i] && !first)
                write(1, "   ", 3);
            while (argv[1][i] && argv[1][i] != ' ' && argv[1][i] != '\t') {
                write(1, &argv[1][i], 1);
                first = 0;
                i++;
            }
        }
    }
    write(1, "\n", 1);
    return (0);
}
```

---

## 35. ft_atoi_base

### 📝 Treść
Funkcja `int ft_atoi_base(const char *str, int base)` — konwertuje string w dowolnym systemie (2-16) na int. Obsługa minusa, cyfr 0-9 i liter A-F/a-f.

### 💡 Jak to rozgryźć
- Cyfry: `c - '0'`
- Wielkie litery A-F: `c - 'A' + 10` = `c - 55` → w kodzie jako `c - '7'` (bo 'A' = 65, 65-7=58... właściwie to `c - 55`)
- Małe litery a-f: `c - 'a' + 10` = `c - 87` → w kodzie jako `c - 'W'`

**Uwaga:** W kodzie autora pojawia się magia z `- '7'` i `- 'W'`:
- `'A' - '7' = 65 - 55 = 10` ✓
- `'a' - 'W' = 97 - 87 = 10` ✓

To sprytny trick, ale możesz też zrobić czytelniej z if/else.

```c
int ft_atoi_base(const char *str, int base) {
    int i = 0, sign = 1, result = 0;

    if (str[i] == '-') {
        sign = -1;
        i++;
    }
    while (str[i]) {
        if (str[i] >= '0' && str[i] <= '9')
            result = result * base + (str[i] - '0');
        else if (str[i] >= 'A' && str[i] <= 'F')
            result = result * base + (str[i] - 'A' + 10);
        else if (str[i] >= 'a' && str[i] <= 'f')
            result = result * base + (str[i] - 'a' + 10);
        i++;
    }
    return (sign * result);
}
```

---

## 36. ft_list_size

### 📝 Treść
Funkcja `int ft_list_size(t_list *begin_list)` — zwraca liczbę elementów w liście.

### 💡 Jak to rozgryźć
Klasyczna iteracja po linked liście: `while (lst) { count++; lst = lst->next; }`

Potrzebujesz **struktury `t_list`** (z pliku nagłówkowego):
```c
typedef struct s_list {
    void *data;
    struct s_list *next;
} t_list;
```

```c
#include "ft_list.h"

int ft_list_size(t_list *begin_list) {
    int len = 0;

    while (begin_list) {
        len++;
        begin_list = begin_list->next;
    }
    return (len);
}
```

---

## 37. ft_range

### 📝 Treść
Funkcja `int *ft_range(int start, int end)` — alokuje tablicę intów od start do end (włącznie, w kolejności rosnącej lub malejącej). Zwraca NULL jeśli malloc fail.

### 💡 Jak to rozgryźć
1. Oblicz długość: `len = (start <= end) ? end - start + 1 : start - end + 1`
2. `malloc(sizeof(int) * len)`
3. Wypełnij: `start + i` (rosnąco) lub `start - i` (malejąco)

```c
#include <stdlib.h>

int *ft_range(int start, int end) {
    int len, i;
    int *result;

    if (start <= end)
        len = end - start + 1;
    else
        len = start - end + 1;
    result = malloc(sizeof(int) * len);
    if (!result)
        return (NULL);
    i = 0;
    while (i < len) {
        if (start <= end)
            result[i] = start + i;
        else
            result[i] = start - i;
        i++;
    }
    return (result);
}
```

---

## 38. ft_rrange

### 📝 Treść
Jak `ft_range`, ale zwraca tablicę w ODWROTNEJ kolejności: `[end, ..., start]`.

### 💡 Jak to rozgryźć
Prawie identyczne jak `ft_range`, tylko wypełniasz od `end` zamiast od `start`:
- Rosnąco: `end - i`
- Malejąco: `end + i`

```c
#include <stdlib.h>

int *ft_rrange(int start, int end) {
    int len, i;
    int *result;

    if (start <= end)
        len = end - start + 1;
    else
        len = start - end + 1;
    result = malloc(sizeof(int) * len);
    if (!result)
        return (NULL);
    i = 0;
    while (i < len) {
        if (start <= end)
            result[i] = end - i;
        else
            result[i] = end + i;
        i++;
    }
    return (result);
}
```

---

## 39. hidenp

### 📝 Treść
Program z 2 stringami. Wypisz `1` jeśli s1 jest "ukryte" w s2 (znaki s1 występują w s2 w tej samej kolejności). W przeciwnym razie `0`.

### 💡 Jak to rozgryźć
**Technika dwóch wskaźników** — taka sama jak `wdmatch`:
- `i` dla s1, `j` dla s2
- Gdy `s1[i] == s2[j]` → `i++`
- Zawsze `j++`
- Jeśli `s1[i] == '\0'` → wypisz `1`, w przeciwnym razie `0`.

```c
#include <unistd.h>

int main(int argc, char **argv) {
    int i = 0, j = 0;

    if (argc == 3) {
        while (argv[1][i] && argv[2][j]) {
            if (argv[1][i] == argv[2][j])
                i++;
            j++;
        }
        if (argv[1][i] == '\0')
            write(1, "1\n", 2);
        else
            write(1, "0\n", 2);
    } else
        write(1, "\n", 1);
    return (0);
}
```

---

## 40. lcm

### 📝 Treść
Funkcja `unsigned int lcm(unsigned int a, unsigned int b)` — najmniejsza wspólna wielokrotność (NWW / LCM).

### 💡 Jak to rozgryźć
**Bez użycia NWD:** Zacznij od `a` i dodawaj `a` aż wynik będzie podzielny przez `b`.

Alternatywnie (z NWD): `lcm(a,b) = a * b / gcd(a,b)` — ale to wymagałoby dodatkowej funkcji.

```c
unsigned int lcm(unsigned int a, unsigned int b) {
    unsigned int multiple;

    if (a == 0 || b == 0)
        return (0);
    multiple = a;
    while (multiple % b != 0)
        multiple += a;
    return (multiple);
}
```

---

## 41. paramsum

### 📝 Treść
Wypisz liczbę argumentów przekazanych do programu (bez nazwy programu).

### 💡 Jak to rozgryźć
Po prostu `argc - 1`. Potrzebujesz tylko `ft_putnbr` do wypisania liczby.

```c
#include <unistd.h>

void ft_putnbr(int n) {
    char c;
    if (n >= 10)
        ft_putnbr(n / 10);
    c = n % 10 + '0';
    write(1, &c, 1);
}

int main(int argc, char **argv) {
    (void)argv;
    ft_putnbr(argc - 1);
    write(1, "\n", 1);
    return (0);
}
```

---

## 42. pgcd

### 📝 Treść
Program: weź 2 liczby z argv[1] i argv[2], wypisz ich NWD (PGCD = GCD).

### 💡 Jak to rozgryźć
**Algorytm Euklidesa:** `while(b) { t=b; b=a%b; a=t; } return a;`

W rozwiązaniu użyto brute-force (sprawdzanie każdej liczby od 1), ale Euklides jest szybszy i bardziej elegancki.

```c
#include <stdlib.h>
#include <stdio.h>

int main(int argc, char **argv) {
    if (argc == 3) {
        int a = atoi(argv[1]), b = atoi(argv[2]);
        int result = 0, div = 1;

        while (div <= a && div <= b) {
            if (a % div == 0 && b % div == 0)
                result = div;
            div++;
        }
        printf("%d", result);
    }
    printf("\n");
    return (0);
}
```

---

## 43. print_hex

### 📝 Treść
Program: weź liczbę z argv[1], wypisz ją w systemie szesnastkowym (małe litery).

### 💡 Jak to rozgryźć
- Tablica `"0123456789abcdef"` jako lookup.
- Rekurencyjnie: `if (n >= 16) print_hex(n / 16); write(base[n % 16]);`

```c
#include <unistd.h>

void print_hex(unsigned int n) {
    char *base = "0123456789abcdef";
    if (n >= 16)
        print_hex(n / 16);
    write(1, &base[n % 16], 1);
}

int ft_atoi(char *str) {
    int i = 0, nbr = 0;
    while (str[i] >= '0' && str[i] <= '9') {
        nbr = nbr * 10 + (str[i] - '0');
        i++;
    }
    return (nbr);
}

int main(int argc, char **argv) {
    if (argc == 2)
        print_hex(ft_atoi(argv[1]));
    write(1, "\n", 1);
    return (0);
}
```

---

## 44. rstr_capitalizer

### 📝 Treść
Program z wieloma argumentami. Dla każdego: OSTATNIA litera każdego słowa → uppercase. Reszta liter → lowercase.

### 💡 Jak to rozgryźć
- Patrzysz na `str[i+1]` — jeśli to separator (spacja, tab, `\0`) → jesteś na ostatniej literze → uppercase.
- W przeciwnym razie → lowercase.

```c
#include <unistd.h>

int is_alpha(char c) {
    return ((c >= 'a' && c <= 'z') || (c >= 'A' && c <= 'Z'));
}

void capitalize(char *str) {
    int i = 0;
    char c;

    while (str[i]) {
        c = str[i];
        if (c >= 'A' && c <= 'Z')
            c += 32;
        if (is_alpha(c) && (str[i + 1] == '\0'
            || str[i + 1] == ' ' || str[i + 1] == '\t'))
            c -= 32;
        write(1, &c, 1);
        i++;
    }
}

int main(int argc, char **argv) {
    int i = 1;
    while (i < argc) {
        capitalize(argv[i]);
        write(1, "\n", 1);
        i++;
    }
    if (argc == 1)
        write(1, "\n", 1);
    return (0);
}
```

---

## 45. str_capitalizer

### 📝 Treść
Program z wieloma argumentami. Dla każdego: PIERWSZA litera każdego słowa → uppercase. Reszta liter → lowercase.

### 💡 Jak to rozgryźć
Flaga `start` — ustawiana na 1 po każdym separatorze. Gdy `start == 1` i trafisz na literę → uppercase.

```c
#include <unistd.h>

void capitalize(char *str) {
    int i = 0, start = 1;
    char c;

    while (str[i]) {
        c = str[i];
        if (start && c >= 'a' && c <= 'z')
            c -= 32;
        else if (!start && c >= 'A' && c <= 'Z')
            c += 32;
        if (str[i] == ' ' || str[i] == '\t')
            start = 1;
        else
            start = 0;
        write(1, &c, 1);
        i++;
    }
}

int main(int argc, char **argv) {
    int i = 1;
    while (i < argc) {
        capitalize(argv[i]);
        write(1, "\n", 1);
        i++;
    }
    if (argc == 1)
        write(1, "\n", 1);
    return (0);
}
```

---

## 46. tab_mult

### 📝 Treść
Program: weź liczbę z argv[1], wypisz tabliczkę mnożenia 1-9 tej liczby w formacie `1 x 5 = 5`.

### 💡 Jak to rozgryźć
Potrzebujesz `ft_atoi`, `ft_putnbr` i `put_str`. Format: `putnbr(i) + " x " + putnbr(n) + " = " + putnbr(i*n) + "\n"`.

```c
#include <unistd.h>

void put_str(char *str) {
    int i = 0;
    while (str[i])
        write(1, &str[i++], 1);
}

int ft_atoi(char *str) {
    int result = 0, i = 0;
    while (str[i] >= '0' && str[i] <= '9') {
        result = result * 10 + (str[i] - '0');
        i++;
    }
    return (result);
}

void put_nbr(int n) {
    char *dec = "0123456789";
    if (n > 9) {
        put_nbr(n / 10);
        put_nbr(n % 10);
    } else {
        write(1, &dec[n], 1);
    }
}

int main(int argc, char **argv) {
    if (argc == 2) {
        int n = ft_atoi(argv[1]);
        int i = 1;
        while (i <= 9) {
            put_nbr(i);
            put_str(" x ");
            put_nbr(n);
            put_str(" = ");
            put_nbr(i * n);
            put_str("\n");
            i++;
        }
    } else {
        write(1, "\n", 1);
    }
    return (0);
}
```

---

# 📕 LEVEL 4 — 10 ćwiczeń

---

## 47. flood_fill

### 📝 Treść
Funkcja `void flood_fill(char **tab, t_point size, t_point begin)` — wypełnia obszar znaków tym samym kolorem (rekurencyjnie, jak wiadro z farbą w Paint). Wypełnia tylko w pionie i poziomie (nie po skosie). Potrzebujesz pliku `.h` ze strukturą `t_point { int x; int y; }`.

### 💡 Jak to rozgryźć
1. **Warunek stopu:** poza planszą LUB `area[y][x] != to_fill`
2. **Wypełnij** bieżącą komórkę na 'F'
3. **Rekurencja** w 4 kierunkach: góra, dół, lewo, prawo

**Kluczowe:** Musisz zapamiętać oryginalny znak (`to_fill`) PRZED wypełnieniem, bo inaczej stracisz informację co było w środku.

```c
#include "flood_fill.h"

void fill(char **area, t_point size, t_point vec, char to_fill) {
    if (vec.y < 0 || vec.y >= size.y || vec.x < 0 || vec.x >= size.x
        || area[vec.y][vec.x] != to_fill)
        return;
    area[vec.y][vec.x] = 'F';
    fill(area, size, (t_point){vec.x - 1, vec.y}, to_fill);
    fill(area, size, (t_point){vec.x + 1, vec.y}, to_fill);
    fill(area, size, (t_point){vec.x, vec.y - 1}, to_fill);
    fill(area, size, (t_point){vec.x, vec.y + 1}, to_fill);
}

void flood_fill(char **tab, t_point size, t_point begin) {
    fill(tab, size, begin, tab[begin.y][begin.x]);
}
```

**flood_fill.h:**
```c
#ifndef FLOOD_FILL_H
#define FLOOD_FILL_H

typedef struct s_point {
    int x;
    int y;
} t_point;

void flood_fill(char **tab, t_point size, t_point begin);

#endif
```

---

## 48. fprime

### 📝 Treść
Program: weź liczbę z argv[1], wypisz jej rozkład na czynniki pierwsze w formacie `n1*n2*n3`.

### 💡 Jak to rozgryźć
- Zacznij od `div = 2` (najmniejszy pierwszy dzielnik)
- Jeśli `n % div == 0` → wypisz `div`, podziel `n /= div`, i reset `div = 1`
- Jeśli `n == div` → koniec, nie wypisuj `*`
- W przeciwnym razie wypisz `*` i kontynuuj

```c
#include <stdlib.h>
#include <stdio.h>

int main(int argc, char **argv) {
    if (argc == 2) {
        int n = atoi(argv[1]);
        int div = 1;

        if (n == 1)
            printf("1");
        while (n >= ++div) {
            if (n % div == 0) {
                printf("%d", div);
                if (n == div)
                    break;
                printf("*");
                n /= div;
                div = 1;
            }
        }
    }
    printf("\n");
    return (0);
}
```

---

## 49. ft_itoa

### 📝 Treść
Funkcja `char *ft_itoa(int nbr)` — konwertuje int na string. Zwraca zaalokowany string.

### 💡 Jak to rozgryźć
1. **Policz długość:** `len_int()` — uwzględnij minus i zero
2. **Alokuj** `len + 1` bajtów
3. **Wypełniaj od tyłu:** `result[--len] = n % 10 + '0'`
4. Obsłuż minus i INT_MIN (tu konwersja do `long` pomaga).

**Pułapka:** `-2147483648` (INT_MIN) nie mieści się w dodatnim int przy `-n`. Użyj `long`!

```c
#include <stdlib.h>

int len_int(long n) {
    int len = 0;
    if (n <= 0)
        len++;
    while (n) {
        n /= 10;
        len++;
    }
    return (len);
}

char *ft_itoa(int nbr) {
    long n = nbr;
    int len = len_int(n);
    char *result = malloc(len + 1);

    if (!result)
        return (NULL);
    result[len] = '\0';
    if (n < 0) {
        result[0] = '-';
        n = -n;
    }
    if (n == 0)
        result[0] = '0';
    while (n) {
        result[--len] = n % 10 + '0';
        n /= 10;
    }
    return (result);
}
```

---

## 50. ft_list_foreach

### 📝 Treść
Funkcja `void ft_list_foreach(t_list *begin_list, void (*f)(void *))` — dla każdego elementu listy woła funkcję `f` na `data`.

### 💡 Jak to rozgryźć
Prosta iteracja z callbackiem.

**ft_list.h:**
```c
typedef struct s_list {
    void *data;
    struct s_list *next;
} t_list;
```

```c
#include "ft_list.h"

void ft_list_foreach(t_list *begin_list, void (*f)(void *)) {
    while (begin_list) {
        (*f)(begin_list->data);
        begin_list = begin_list->next;
    }
}
```

---

## 51. ft_list_remove_if

### 📝 Treść
Funkcja `void ft_list_remove_if(t_list **begin_list, void *data_ref, int (*cmp)())` — usuwa z listy wszystkie elementy gdzie `cmp(data, data_ref) == 0`.

### 💡 Jak to rozgryźć
**To najtrudniejsze ćwiczenie z listą!** Kluczowa technika: **podwójny wskaźnik** (`t_list **begin_list`).

- Trzymasz `prev` (poprzedni węzeł) i `current` (bieżący)
- Gdy `cmp == 0`: zapamiętaj next, zaktualizuj prev->next (lub *begin_list jeśli pierwszy), `free(current)`, przejdź do next
- W przeciwnym razie: `prev = current`, `current = current->next`

```c
#include "ft_list.h"
#include <stdlib.h>

void ft_list_remove_if(t_list **begin_list, void *data_ref, int (*cmp)()) {
    t_list *current = *begin_list;
    t_list *prev = NULL;
    t_list *tmp;

    while (current) {
        if (cmp(current->data, data_ref) == 0) {
            tmp = current->next;
            if (prev)
                prev->next = tmp;
            else
                *begin_list = tmp;
            free(current);
            current = tmp;
        } else {
            prev = current;
            current = current->next;
        }
    }
}
```

---

## 52. ft_split

### 📝 Treść
Funkcja `char **ft_split(char *str)` — dzieli string na słowa (separatory: spacja, tab, newline). Zwraca NULL-terminated tablicę stringów.

### 💡 Jak to rozgryźć
**To NAJWAŻNIEJSZE ćwiczenie w całym egzaminie!** Prawie zawsze wypada na Level 4.

1. **`count_words`** — policz słowa: skip separatory → traf na znak → count++ → skip słowo.
2. **`word_dup`** — skopiuj podstring od `start` do `end`, `malloc(end-start+1)`.
3. **`ft_split`** — alokuj `(count+1) * sizeof(char*)`, dla każdego słowa alokuj i skopiuj, ostatni element ustaw na NULL.

```c
#include <stdlib.h>

int is_sep(char c) {
    return (c == ' ' || c == '\t' || c == '\n');
}

int count_words(char *str) {
    int count = 0, i = 0;
    while (str[i]) {
        while (str[i] && is_sep(str[i]))
            i++;
        if (str[i] && !is_sep(str[i])) {
            count++;
            while (str[i] && !is_sep(str[i]))
                i++;
        }
    }
    return (count);
}

char *word_dup(char *str, int start, int end) {
    char *word = malloc(end - start + 1);
    int i = 0;
    while (start < end)
        word[i++] = str[start++];
    word[i] = '\0';
    return (word);
}

char **ft_split(char *str) {
    char **split = malloc(sizeof(char *) * (count_words(str) + 1));
    int i = 0, j = 0, start;

    if (!split)
        return (NULL);
    while (str[i]) {
        while (str[i] && is_sep(str[i]))
            i++;
        start = i;
        while (str[i] && !is_sep(str[i]))
            i++;
        if (i > start)
            split[j++] = word_dup(str, start, i);
    }
    split[j] = NULL;
    return (split);
}
```

---

## 53. rev_wstr

### 📝 Treść
Program: wypisz słowa w odwrotnej kolejności (ostatnie słowo pierwsze itd). Nadmiarowe spacje usunięte.

### 💡 Jak to rozgryźć
Idź od końca stringu:
1. Skip whitespace → `end = i`
2. Cofaj się do spacji → `start = i + 1`
3. Wypisz słowo od `start` do `end`
4. Jeśli są jeszcze słowa przed → wypisz spację

```c
#include <unistd.h>

int main(int argc, char **argv) {
    int i, end, j;

    if (argc == 2) {
        i = 0;
        while (argv[1][i])
            i++;
        i--;
        while (i >= 0) {
            while (i >= 0 && (argv[1][i] == ' ' || argv[1][i] == '\t'))
                i--;
            end = i;
            while (i >= 0 && argv[1][i] != ' ' && argv[1][i] != '\t')
                i--;
            j = i + 1;
            while (j <= end)
                write(1, &argv[1][j++], 1);
            if (i >= 0 && end >= 0)
                write(1, " ", 1);
        }
    }
    write(1, "\n", 1);
    return (0);
}
```

---

## 54. rostring

### 📝 Treść
Program: przesuń pierwsze słowo na koniec. Np. "abc def ghi" → "def ghi abc".

### 💡 Jak to rozgryźć
1. Znajdź pierwsze słowo (zapamiętaj `start` i `end`).
2. Wypisz resztę stringu (od `end` do końca) z `epur_str`-like spacjami.
3. Jeśli są inne słowa → wypisz spację + pierwsze słowo.
4. Jeśli tylko jedno słowo → po prostu wypisz je.

```c
#include <unistd.h>

int print_words(char *s, int start) {
    int i = start, first = 1;
    while (s[i]) {
        while (s[i] == ' ' || s[i] == '\t')
            i++;
        if (s[i] && !first)
            write(1, " ", 1);
        while (s[i] && s[i] != ' ' && s[i] != '\t') {
            write(1, &s[i], 1);
            first = 0;
            i++;
        }
    }
    return (!first);
}

void write_word(char *s, int start, int end) {
    while (start < end)
        write(1, &s[start++], 1);
}

int main(int argc, char **argv) {
    int i = 0, w1s;
    if (argc >= 2) {
        while (argv[1][i] == ' ' || argv[1][i] == '\t')
            i++;
        w1s = i;
        while (argv[1][i] && argv[1][i] != ' ' && argv[1][i] != '\t')
            i++;
        if (print_words(argv[1], i))
            write(1, " ", 1);
        write_word(argv[1], w1s, i);
    }
    write(1, "\n", 1);
    return (0);
}
```

---

## 55. sort_int_tab

### 📝 Treść
Funkcja `void sort_int_tab(int *tab, unsigned int size)` — sortuje tablicę intów rosnąco.

### 💡 Jak to rozgryźć
**Bubble sort z restartem** — najprostszy do napisania z pamięci:
- Jeśli `tab[i] > tab[i+1]` → swap i restart (`i = 0`)
- W przeciwnym razie `i++`
- Kończysz gdy `i >= size - 1`

```c
void sort_int_tab(int *tab, unsigned int size) {
    int i = 0, tmp;

    while (i < (int)size - 1) {
        if (tab[i] > tab[i + 1]) {
            tmp = tab[i];
            tab[i] = tab[i + 1];
            tab[i + 1] = tmp;
            i = 0;
        } else {
            i++;
        }
    }
}
```

---

## 56. sort_list

### 📝 Treść
Funkcja `t_list *sort_list(t_list *lst, int (*cmp)(int, int))` — sortuje listę używając funkcji porównującej. Zwraca posortowaną listę.

### 💡 Jak to rozgryźć
**Bubble sort na liście:**
- Zewnętrzna pętla: dopóki były swapy
- Wewnętrzna pętla: iteruj po liście, jeśli `!cmp(node->data, node->next->data)` (czyli `node > next`) → swap wartości (nie wskaźników!)
- `swapped = 1` oznacza że trzeba kolejną iterację

**list.h:**
```c
typedef struct s_list {
    int data;
    struct s_list *next;
} t_list;
```

```c
#include "list.h"

t_list *sort_list(t_list *lst, int (*cmp)(int, int)) {
    t_list *node;
    int tmp, swapped = 1;

    while (swapped) {
        swapped = 0;
        node = lst;
        while (node && node->next) {
            if (!cmp(node->data, node->next->data)) {
                tmp = node->data;
                node->data = node->next->data;
                node->next->data = tmp;
                swapped = 1;
            }
            node = node->next;
        }
    }
    return (lst);
}
```

---

# 🔥 TOP 10 — Najczęstsze ćwiczenia na egzaminie

| # | Ćwiczenie | Level | Kluczowa technika |
|---|-----------|-------|-------------------|
| 1 | **union** | 2 | Tablica `int seen[256]` |
| 2 | **ft_split** | 4 | `malloc`, liczenie słów, NULL-terminated |
| 3 | **ft_atoi** | 2 | String → int, whitespace, sign |
| 4 | **add_prime_sum** | 3 | `is_prime`, `ft_atoi`, `ft_putnbr` |
| 5 | **hidenp** | 3 | Dwa wskaźniki (i, j) |
| 6 | **flood_fill** | 4 | Rekurencja 2D |
| 7 | **epur_str** | 3 | Skip whitespace, flaga `first` |
| 8 | **ft_list_remove_if** | 4 | Podwójny wskaźnik, `free` |
| 9 | **wdmatch** | 2 | Dwa wskaźniki |
| 10 | **sort_list** / **sort_int_tab** | 4 | Bubble sort |

---

# ⚡ Strategia na egzamin

1. **Zacznij od helperów:** `ft_atoi`, `ft_putnbr`, `ft_strlen`, `is_prime` — będziesz ich używał w co drugim zadaniu.
2. **Czytaj dokładnie treść:** zwróć uwagę na `argc`, separatory, czy `\n` ma być zawsze.
3. **Testuj przykłady z zadania** przed oddaniem.
4. **Kompiluj z `-Wall -Wextra -Werror`** — to samo co Moulinette.
5. **Nie panikuj** — jeśli utkniesz, przejdź do następnego. Każdy level ma zapasową pulę zadań.

---

# 🧪 Jak trenować

- **[42_EXAM Simulator (JCluzet)](https://github.com/JCluzet/42_EXAM)** — lokalne środowisko egzaminacyjne
- **[Grademe.fr](https://grademe.fr)** — sprawdzanie pojedynczych ćwiczeń online

**Metoda na każde ćwiczenie:**
1. Przeczytaj README (treść zadania)
2. **Zamknij** rozwiązanie
3. Napisz swoje od zera
4. `cc -Wall -Wextra -Werror plik.c`
5. Przetestuj na przykładach z zadania
6. Dopiero teraz porównaj z podanym rozwiązaniem

---

Powodzenia na egzaminie! 🍀
