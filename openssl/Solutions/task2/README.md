# Task 2. Решение

В каталоге `openssl/Tasks/task2` расшифруйте каждый файл командой вида:

```bash
openssl enc -d -aes-256-cbc -md sha256 -in secret_9.txt.enc -k friends
```

Для 10 класса запустите `python3 brute_10.py` из каталога решения.

### 11 класс. Hashcat

В каталоге `openssl/Tasks/task2` выполните команды ниже. Режим `-m 1400` соответствует SHA-256 без соли, а `-a 0` перебирает слова из файла.

```bash
hashcat -m 1400 -a 0 password_11.sha256 words.txt
hashcat -m 1400 password_11.sha256 --show --outfile-format 2
openssl enc -d -aes-256-cbc -md sha256 -in secret_11.txt.enc
```

Вторая команда выводит найденный пароль из хранилища результатов Hashcat. Введите его при запросе OpenSSL.

| Файл | Пароль | Флаг |
|---|---|---|
| `secret_9.txt.enc` | `friends` | `FLAG{75274ad21fc2188414cc}` |
| `secret_10.txt.enc` | `friend` | `FLAG{6b4c0e7ac9e1d251b4cd}` |
| `secret_11.txt.enc` | `textuarist` | `FLAG{1810c4e422142cf8c373}` |
