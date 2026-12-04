while IFS= read -r pw; do flag=$(openssl enc -d -aes-256-cbc -md sha256 -in secret_10.txt.enc -pass stdin <<< "$pw" 2>/dev/null | grep -axE 'FLAG\{[0-9a-f]{20}\}') || continue
  printf 'Пароль: %s\nФлаг: %s\n' "$pw" "$flag"; break; done < words.txt
