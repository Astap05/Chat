# Скрипты активации проекта

Этот проект включает скрипты для быстрого запуска всех сервисов.

## Доступные скрипты

### Windows
- **`activate.ps1`** - Основной PowerShell скрипт
- **`activate.bat`** - Обёртка для простого запуска (двойной клик)

### Linux/Mac
- **`activate.sh`** - Bash скрипт

## Использование

### Windows (PowerShell)
```powershell
# Запуск через Docker (по умолчанию)
.\activate.ps1
# или
.\activate.ps1 -Docker

# Нативный запуск
.\activate.ps1 -Native

# Справка
.\activate.ps1 -Help
```

### Windows (Batch - двойной клик)
Просто дважды кликните на `activate.bat` для запуска через Docker.

### Linux/Mac
```bash
# Сделать скрипт исполняемым (первый раз)
chmod +x activate.sh

# Запуск через Docker (по умолчанию)
./activate.sh
# или
./activate.sh --docker

# Нативный запуск
./activate.sh --native

# Справка
./activate.sh --help
```

## Режимы запуска

### Docker режим (по умолчанию)
- Автоматически проверяет наличие Docker и docker-compose
- Предупреждает о необходимости установить `HUGGING_FACE_TOKEN`
- Запускает `docker-compose up --build`

### Нативный режим
- Проверяет наличие зависимостей (uv, bun)
- Проверяет наличие .env файлов
- **Проверяет наличие HUGGING_FACE_TOKEN в medgemma .env файле**
- **Проверяет правильность портов в .env файлах**
- Запускает каждый сервис в отдельном окне/процессе:
  - Storage service (порт **6969**)
  - Medgemma service (порт **6970**) - **требует валидный HUGGING_FACE_TOKEN**
  - Gateway service (порт **8000**)
  - Frontend (порт **3000**)

## Требования

### Docker режим
- Docker Desktop
- docker-compose
- Переменная окружения `HUGGING_FACE_TOKEN` (опционально, но рекомендуется)

### Нативный режим
- [uv](https://docs.astral.sh/uv/) - менеджер зависимостей Python
- [bun](https://bun.com/) - JavaScript runtime
- Настроенные .env файлы для каждого сервиса
- **ВАЖНО: Валидный Hugging Face токен в `services/medgemma/.env`**
  - Получите токен: https://huggingface.co/settings/tokens
  - Добавьте в файл: `HUGGING_FACE_TOKEN=your_token_here`

## Примечания

- При нативном запуске каждый сервис открывается в отдельном окне PowerShell (Windows) или запускается в фоне (Linux/Mac)
- Для остановки сервисов закройте соответствующие окна или используйте Ctrl+C
- Убедитесь, что порты 3000, 6969, 6970 и 8000 свободны
- **Ошибка "Invalid user token" при запуске medgemma означает, что токен Hugging Face отсутствует или недействителен**
  - Проверьте файл `services/medgemma/.env`
  - Убедитесь, что токен указан правильно: `HUGGING_FACE_TOKEN=your_actual_token`
  - Получите новый токен, если текущий не работает: https://huggingface.co/settings/tokens
- **Ошибка "error while attempting to bind on address" означает конфликт портов**
  - Убедитесь, что в `.env` файлах указаны правильные порты:
    - `services/storage/.env`: `PORT=6969`
    - `services/medgemma/.env`: `PORT=6970`
    - `services/gateway/.env`: `PORT=8000`
  - Проверьте, что порты не заняты другими процессами
- **Ошибка "Cannot find path ... front/build" или "Module not found index.js"**
  - Frontend должен быть собран перед запуском: `cd front && bun run build`
  - После сборки с `adapter-node` файл должен находиться в `build/index.js`
  - **Важно:** Если директория `build` не создается после сборки, скрипт автоматически использует `bun run dev` (режим разработки) как альтернативу
  - Скрипт активации автоматически собирает frontend, если директория `build` отсутствует
  - Если сборка не удалась, проверьте ошибки в консоли и убедитесь, что все зависимости установлены
  - **Ошибка "Cannot find module ... manifest.js" при preview:**
    - Это означает, что сборка не создала необходимые файлы для preview режима
    - Скрипт автоматически переключится на `bun run dev`, который всегда работает
    - Для production используйте Docker режим, где сборка работает корректно

