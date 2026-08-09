# 🎯 Exam Rank 02 — Kompletny Przewodnik

> Na podstawie repo [alexhiguera/Exam_Rank_02_42_School](https://github.com/alexhiguera/Exam_Rank_02_42_School) — 56 rozwiązanych ćwiczeń.

---

## 📋 Struktura egzaminu

Egzamin ma **4 poziomy trudności**. Zaczynasz od Level 1. Żeby zdać, musisz przejść Level 1 + Level 2 (albo więcej — zależnie od campusu). Każdy kod jest kompilowany i sprawdzany przez Moulinette.

| Level | Liczba ćwiczeń | Charakterystyka |
|-------|---------------|-----------------|
| **Level 1** | 12 | Podstawy: `write()`, pętle, ASCII |
| **Level 2** | 19 | Funkcje string, arytmetyka, bity |
| **Level 3** | 15 | Trudniejszy string, linked listy, matematyka |
| **Level 4** | 10 | `ft_split`, `flood_fill`, sortowanie, `ft_itoa` |

---

## 🧠 Dwa typy zadań

### 1. **Program** (z `main`)
- Ma `int main(int argc, char **argv)`
- Kończy się `write(1, "\n", 1)`
- Dozwolone tylko: `write` (czasem `exit`)
- **Prawie cały Level 1 i 2, część Level 3**

```c
// SZKIELET PROGRAMU
#include <unistd.h>

int main(int argc, char **argv)
{
    if (argc == 2)              // sprawdź liczbę argumentów
    {
        // twoja logika
    }
    write(1, "\n", 1);          // zawsze nowa linia na końcu
    return (0);
}
```

### 2. **Funkcja** (bez `main`)
- Deklarujesz tylko funkcję
- Nie ma `write` (chyba że dozwolone)
- Dozwolone: `malloc`, `free`
- **Kilka w Level 2, większość Level 3 i 4**

```c
// SZKIELET FUNKCJI
char    **ft_split(char *str)
{
    // twoja implementacja
}
```

---

## 🔑 Kluczowe wzorce i techniki

### 🔸 1. Iteracja przez string

```c
int i = 0;
while (str[i])          // lub: while (str[i] != '\0')
{
    // operuj na str[i]
    i++;
}
```

### 🔸 2. Skipowanie whitespace'ów

```c
while (str[i] == ' ' || str[i] == '\t')
    i++;
```

### 🔸 3. Wypisywanie znaku przez write

```c
write(1, &c, 1);       // pojedynczy znak
write(1, "abc\n", 4);  // string
```

### 🔸 4. ASCII — najważniejsze formuły

```c
// Cyfra → wartość
int val = c - '0';           // '5' → 5

// Wartość → cyfra
char c = val + '0';          // 5 → '5'

// Pozycja litery w alfabecie (0-indexed)
int pos = c - 'a';           // 'c' → 2
int pos = c - 'A';           // 'C' → 2

// Mała ↔ wielka
if (c >= 'a' && c <= 'z')    // mała litera
    c -= 32;                  // → wielka
if (c >= 'A' && c <= 'Z')    // wielka litera
    c += 32;                  // → mała
```

### 🔸 5. Technika dwóch wskaźników (hidenp, wdmatch)

```c
// Czy znaki s1 występują w s2 w tej samej kolejności?
int i = 0, j = 0;
while (s1[i] && s2[j])
{
    if (s1[i] == s2[j])
        i++;         // znalazłeś znak z s1 → przesuń i
    j++;             // zawsze przesuń j
}
// Jeśli doszedłeś do końca s1 → sukces
if (s1[i] == '\0')
    // s1 jest w s2
```

### 🔸 6. Tablica jako lookup (union, print_hex, wdmatch)

```c
// Tablica 256-elementowa (dla wszystkich ASCII)
int seen[256] = {0};              // inicjalizacja zerami
seen[(unsigned char)c] = 1;      // oznacz jako widziane
if (!seen[(unsigned char)c])     // jeśli jeszcze nie widziane...
```

### 🔸 7. ft_atoi — konwersja string → int

```c
int ft_atoi(char *str)
{
    int i = 0;
    int sign = 1;
    int result = 0;

    // skip whitespaces
    while (str[i] == ' ' || str[i] == '\t' || str[i] == '\n'
           || str[i] == '\r' || str[i] == '\f' || str[i] == '\v')
        i++;
    // znak
    if (str[i] == '+' || str[i] == '-')
    {
        if (str[i] == '-')
            sign = -1;
        i++;
    }
    // cyfry
    while (str[i] >= '0' && str[i] <= '9')
    {
        result = result * 10 + (str[i] - '0');
        i++;
    }
    return (result * sign);
}
```

### 🔸 8. ft_putnbr — wypisywanie liczby

```c
void ft_putnbr(int n)
{
    char c;
    if (n >= 10)
        ft_putnbr(n / 10);
    c = (n % 10) + '0';
    write(1, &c, 1);
}
```

### 🔸 9. Sprawdzanie czy liczba jest pierwsza

```c
int is_prime(int n)
{
    int i = 2;

    if (n < 2)
        return (0);
    while (i * i <= n)      // wystarczy sprawdzić do √n
    {
        if (n % i == 0)
            return (0);
        i++;
    }
    return (1);
}
```

### 🔸 10. malloc i tablice stringów (ft_split)

```c
// Liczenie słów
int count_words(char *str) { ... }

// Duplikowanie podstringa
char *word_dup(char *str, int start, int end)
{
    char *word = malloc(sizeof(char) * (end - start + 1));
    int i = 0;
    while (start < end)
        word[i++] = str[start++];
    word[i] = '\0';
    return (word);
}

// Alokacja tablicy
char **split = malloc(sizeof(char *) * (count_words(str) + 1));
split[j] = word_dup(str, start, i);
split[j] = NULL;  // NULL-terminated!
```

### 🔸 11. Rekurencja (flood_fill, add_prime_sum)

```c
// Rekurencyjne wypełnianie obszaru (flood_fill)
void fill(char **area, t_point size, t_point vec, char to_fill)
{
    // 1. Warunek stopu: poza planszą lub nie ten sam znak
    if (vec.y < 0 || vec.y >= size.y || vec.x < 0 || vec.x >= size.x
        || area[vec.y][vec.x] != to_fill)
        return;

    // 2. Wypełnij
    area[vec.y][vec.x] = 'F';

    // 3. Wywołaj rekurencyjnie w 4 kierunkach
    fill(area, size, (t_point){vec.x - 1, vec.y}, to_fill);
    fill(area, size, (t_point){vec.x + 1, vec.y}, to_fill);
    fill(area, size, (t_point){vec.x, vec.y - 1}, to_fill);
    fill(area, size, (t_point){vec.x, vec.y + 1}, to_fill);
}
```

---

## 📊 Poziomy — co MUSISZ umieć

### 🟢 Level 1 (12 ćwiczeń)

| Ćwiczenie | Kluczowa umiejętność |
|-----------|---------------------|
| `first_word` | Skip whitespace, wypisz do spacji |
| `fizzbuzz` | Pętla 1-100, modulo `%`, warunki |
| `ft_putstr` | `write(1, str, len)` — długość liczona ręcznie |
| `ft_strcpy` | Kopiowanie stringów: `while(dest[i] = src[i])` |
| `ft_strlen` | Liczenie długości: `while(str[len]) len++` |
| `ft_swap` | Swap przez wskaźniki: `tmp = *a; *a = *b; *b = tmp` |
| `repeat_alpha` | `write` w pętli, `c - 'a'` do liczby powtórzeń |
| `rev_print` | Odwrócenie stringu: `len--` od końca |
| `rot_13` | `c + 13`, zawijanie alfabetu (`if > 'z'`) |
| `rotone` | `c + 1`, zawijanie |
| `search_and_replace` | Znajdź `argv[2][0]`, zamień na `argv[3][0]` |
| `ulstr` | `c += 32` / `c -= 32` |

**🎯 Po Level 1 umiesz:** pętle, `write`, ASCII, stringi, wskaźniki.

---

### 🟡 Level 2 (19 ćwiczeń)

| Ćwiczenie | Kluczowa umiejętność |
|-----------|---------------------|
| `alpha_mirror` | `'z' - (c - 'a')` — odbicie lustrzane |
| `camel_to_snake` | Wielka → `_mala`, skip pierwszej |
| `do_op` | Arytmetyka: `+ - * / %`, `ft_atoi`, `ft_putnbr` |
| `ft_atoi` | Pełna implementacja (whitespace, sign) |
| `ft_strcmp` | Porównywanie: `while(s1[i]==s2[i] && s1[i])` |
| `ft_strcspn` | Pierwsze wystąpienie dowolnego znaku z charset |
| `ft_strdup` | `malloc` + `ft_strcpy` |
| `ft_strpbrk` | Pierwszy znak z charset w stringu |
| `ft_strrev` | Odwracanie w miejscu (swap i++, j--) |
| `ft_strspn` | Długość prefixu z charset |
| `is_power_of_2` | `n > 0 && (n & (n - 1)) == 0` |
| `last_word` | Idź na koniec, skip whitespace, cofnij do spacji |
| `max` | `if (tab[i] > max) max = tab[i]` |
| `print_bits` | Wypisz 8 bitów: `(n >> i) & 1` |
| `reverse_bits` | Odwróć kolejność bitów |
| `snake_to_camel` | `_litera` → usuwanie `_`, uppercase |
| `swap_bits` | `((n & 0x0F) << 4) \| ((n & 0xF0) >> 4)` |
| `union` | Tablica `int seen[256]`, wypisz bez powtórzeń |
| `wdmatch` | Dwa wskaźniki: czy s1 można ułożyć z s2 |

**🎯 Po Level 2 umiesz:** manipulacje bitowe, `malloc`, więcej technik string.

---

### 🟠 Level 3 (15 ćwiczeń)

| Ćwiczenie | Kluczowa umiejętność |
|-----------|---------------------|
| `add_prime_sum` | `is_prime()`, `ft_atoi`, `ft_putnbr`, sumowanie |
| `epur_str` | Usuń nadmiarowe spacje (tylko jedna między słowami) |
| `expand_str` | Zamień spacje/taby na 3 spacje |
| `ft_atoi_base` | Konwersja w dowolnym systemie (2-16) |
| `ft_list_size` | `while(lst){count++; lst=lst->next;}` |
| `ft_range` | `malloc` tablicy int od min do max |
| `ft_rrange` | To samo ale w odwrotnej kolejności |
| `hidenp` | Technika dwóch wskaźników |
| `lcm` | `a * b / gcd(a, b)` — NWW przez NWD |
| `paramsum` | `argc - 1` + `ft_putnbr` |
| `pgcd` | Algorytm Euklidesa: `while(b) { t=b; b=a%b; a=t; }` |
| `print_hex` | Konwersja na hex: `"0123456789abcdef"[n % 16]` |
| `rstr_capitalizer` | Ostatnia litera każdego słowa → uppercase |
| `str_capitalizer` | Pierwsza litera każdego słowa → uppercase |
| `tab_mult` | Tabliczka mnożenia: `printf` niedozwolone → `ft_putnbr` |

**🎯 Po Level 3 umiesz:** linked listy, `malloc` tablic, algorytmy matematyczne.

---

### 🔴 Level 4 (10 ćwiczeń)

| Ćwiczenie | Kluczowa umiejętność |
|-----------|---------------------|
| `flood_fill` | Rekurencja 2D, wypełnianie obszaru |
| `fprime` | Rozkład na czynniki pierwsze |
| `ft_itoa` | int → string: `malloc`, obsługa ujemnych |
| `ft_list_foreach` | Iteracja po liście z funkcją callback |
| `ft_list_remove_if` | Usuwanie elementów z listy (podwójny wskaźnik!) |
| `ft_split` | Dzielenie stringu na słowa, `malloc` tablicy |
| `rev_wstr` | Odwrócona kolejność słów |
| `rostring` | Rotacja słów (pierwsze na koniec) |
| `sort_int_tab` | Sortowanie tablicy intów (bubble/insertion) |
| `sort_list` | Sortowanie linked listy (swap wartości lub węzłów) |

**🎯 Po Level 4 umiesz:** zaawansowane struktury, rekurencję, pełne programy.

---

## 🚀 Strategia nauki

### Krok 1: Opanuj fundamenty (Level 1)
Zacznij od najprostszych. Te 12 ćwiczeń to absolutne minimum. Nie idź dalej dopóki nie umiesz każdego napisać z pamięci w <5 minut.

### Krok 2: Opanuj helpery
Te funkcje pojawiają się **wielokrotnie** w trudniejszych ćwiczeniach:
- `ft_atoi` — konwersja string → int
- `ft_putnbr` — wypisywanie liczby
- `ft_strlen` — długość stringu
- `ft_strcpy` — kopiowanie stringu

**Miej je w małym palcu!**

### Krok 3: Przerób Level 2
To największy poziom. Skup się na:
1. String functions (`ft_strcmp`, `ft_strcspn`, `ft_strspn`, `ft_strpbrk`, `ft_strrev`, `ft_strdup`)
2. `union` — bardzo częste na egzaminie (tablica 256)
3. `wdmatch` — technika dwóch wskaźników
4. `do_op` — pełny program: atoi + arytmetyka + putnbr

### Krok 4: Level 3 — wzorce
- `hidenp` — dwuwskaźnikowiec
- `add_prime_sum` — kompozycja: atoi + is_prime + putnbr
- `epur_str` / `expand_str` — manipulacja spacjami
- `ft_range` / `ft_rrange` — malloc tablicy

### Krok 5: Level 4 — boss fight
- **`ft_split`** — najważniejsze ćwiczenie w całym egzaminie! Występuje prawie zawsze na Level 4.
- **`flood_fill`** — klasyczna rekurencja
- **`ft_itoa`** — odwrotność atoi
- **`ft_list_remove_if`** — podwójny wskaźnik na liście

---

## ⚡ Egzamin — co musisz wiedzieć

### Środowisko
- Kompilacja: `cc -Wall -Wextra -Werror twoj_plik.c`
- Tylko dozwolone funkcje (najczęściej tylko `write`, `malloc`, `free`)
- Żadnych `printf`, `strlen`, `atoi` — chyba że napiszesz własne!
- Moulinette testuje automatycznie

### Na co Moulinette zwraca uwagę:
1. ✅ **Nazwa pliku** — musi być dokładnie taka jak w zadaniu
2. ✅ **Nagłówek 42** — standardowy header (ten z `/* */`)
3. ✅ **Dokładny output** — łącznie ze spacjami i `\n`
4. ✅ **Liczba argumentów** — `argc == 2`, `argc == 3` itd.
5. ✅ **Zabezpieczenie** — `if (argc != 2)` → tylko `\n`
6. ✅ **Norminette** — kod musi przechodzić normę

### Typowy szablon programu:
```c
/* ************************************************************************** */
/*   Nazwa: twoje_imie                                              :+:      */
/* ************************************************************************** */

#include <unistd.h>

// funkcje pomocnicze

int main(int argc, char **argv)
{
    // 1. Sprawdź argc
    if (argc == 2)
    {
        // 2. Twoja logika
    }
    // 3. Zawsze nowa linia
    write(1, "\n", 1);
    return (0);
}
```

---

## 🧪 Jak trenować

1. **Symulator egzaminu**: [42_EXAM (JCluzet)](https://github.com/JCluzet/42_EXAM) — odpala środowisko egzaminacyjne lokalnie
2. **Grademe.fr** — sprawdza pojedyncze ćwiczenia online
3. **Repo Alex Higuera**: Czytaj `README.md` → pisz sam → porównaj z rozwiązaniem

### Metoda na każde ćwiczenie:
1. Przeczytaj README.md (treść zadania)
2. **ZAMKNIJ** rozwiązanie
3. Napisz swoje od zera
4. `cc -Wall -Wextra -Werror plik.c`
5. Przetestuj na przykładach z zadania
6. Dopiero teraz porównaj z rozwiązaniem w repo

---

## 📝 Ściąga — funkcje które MUSISZ umieć napisać z pamięci

```c
// Długość stringu
int ft_strlen(char *str) {
    int len = 0;
    while (str[len]) len++;
    return (len);
}

// Kopiowanie stringu
char *ft_strcpy(char *dest, char *src) {
    int i = 0;
    while ((dest[i] = src[i])) i++;
    return (dest);
}

// String → int
int ft_atoi(char *str) {
    int i = 0, sign = 1, result = 0;
    while (str[i] == ' ' || (str[i] >= 9 && str[i] <= 13)) i++;
    if (str[i] == '-' || str[i] == '+')
        if (str[i++] == '-') sign = -1;
    while (str[i] >= '0' && str[i] <= '9')
        result = result * 10 + (str[i++] - '0');
    return (result * sign);
}

// Wypisz liczbę
void ft_putnbr(int n) {
    char c;
    if (n >= 10) ft_putnbr(n / 10);
    c = (n % 10) + '0';
    write(1, &c, 1);
}

// Swap intów przez wskaźniki
void ft_swap(int *a, int *b) {
    int tmp = *a;
    *a = *b;
    *b = tmp;
}

// Porównanie stringów
int ft_strcmp(char *s1, char *s2) {
    int i = 0;
    while (s1[i] && s2[i] && s1[i] == s2[i]) i++;
    return ((unsigned char)s1[i] - (unsigned char)s2[i]);
}

// Duplikacja stringu
char *ft_strdup(char *src) {
    int len = 0;
    while (src[len]) len++;
    char *dup = malloc(len + 1);
    int i = 0;
    while (src[i]) { dup[i] = src[i]; i++; }
    dup[i] = '\0';
    return (dup);
}

// NWD (Euklides)
int gcd(int a, int b) {
    int t;
    while (b) { t = b; b = a % b; a = t; }
    return (a);
}

// Czy pierwsza
int is_prime(int n) {
    if (n < 2) return (0);
    for (int i = 2; i * i <= n; i++)
        if (n % i == 0) return (0);
    return (1);
}

// Potęga dwójki
int is_power_of_2(unsigned int n) {
    return (n > 0 && (n & (n - 1)) == 0);
}
```

---

## 🔥 Top 10 najczęstszych ćwiczeń na egzaminie

Według społeczności 42, te ćwiczenia pojawiają się najczęściej:

1. **union** — Level 2, tablica 256 znaków
2. **ft_split** — Level 4, dzielenie stringu
3. **ft_atoi** — Level 2, konwersja
4. **add_prime_sum** — Level 3, sumowanie liczb pierwszych
5. **hidenp** — Level 3, dwa wskaźniki
6. **flood_fill** — Level 4, rekurencja 2D
7. **epur_str** — Level 3, usuwanie spacji
8. **ft_list_remove_if** — Level 4, usuwanie z listy
9. **wdmatch** — Level 2, dwa wskaźniki
10. **sort_list** / **sort_int_tab** — Level 4, sortowanie

---

Powodzenia na egzaminie! 🍀
