# Task 5. Решение

Из каталога раздачи на Linux:

```bash
hashcat -m 1400 -a 0 password.sha256 words.txt
hashcat -m 1400 --show --outfile-format 2 password.sha256 > password.txt
openssl pkcs12 -in issuer.p12 -passin file:password.txt -nocerts -nodes -out issuer.key
printf 'id=LECTURE-05\naction=release\n' > ticket.txt
openssl dgst -sha256 -sign issuer.key -out ticket.sig ticket.txt
./ticket-linux-amd64 ticket.sig
```

На Intel Mac замените имя программы на `./ticket-darwin-amd64`. Программа проверяет подпись закреплённым открытым ключом издателя, затем проверяет содержимое тикета. Флаг вычисляется из действительной подписи.

Пересборка из каталога решения: `CGO_ENABLED=0 GOOS=linux GOARCH=amd64 go build -trimpath -ldflags='-s -w' -o ../../Tasks/task5/ticket-linux-amd64 main.go`.

Проверочный ответ: `FLAG{34c297ec0972c0cbb30ecb63}`.
