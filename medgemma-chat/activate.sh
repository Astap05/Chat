#!/bin/bash
# Скрипт активации проекта Medgemma Chat для Linux/Mac

set -e

DOCKER_MODE=true
NATIVE_MODE=false

# Парсинг аргументов
while [[ $# -gt 0 ]]; do
    case $1 in
        -Docker|--docker)
            DOCKER_MODE=true
            NATIVE_MODE=false
            shift
            ;;
        -Native|--native)
            NATIVE_MODE=true
            DOCKER_MODE=false
            shift
            ;;
        -Help|--help|-h)
            echo "Использование: ./activate.sh [опции]"
            echo ""
            echo "Опции:"
            echo "  -Docker, --docker    Запустить проект через Docker Compose (по умолчанию)"
            echo "  -Native, --native    Запустить проект нативно (требует uv и bun)"
            echo "  -Help, --help, -h    Показать эту справку"
            exit 0
            ;;
        *)
            echo "Неизвестный аргумент: $1"
            exit 1
            ;;
    esac
done

check_command() {
    if ! command -v "$1" &> /dev/null; then
        return 1
    fi
    return 0
}

start_native() {
    echo ""
    echo "=== Нативный запуск проекта ==="
    
    # Проверка зависимостей
    echo ""
    echo "Проверка зависимостей..."
    
    if ! check_command "uv"; then
        echo "ОШИБКА: uv не установлен!"
        echo "Установите uv: https://docs.astral.sh/uv/"
        exit 1
    fi
    
    if ! check_command "bun"; then
        echo "ОШИБКА: bun не установлен!"
        echo "Установите bun: https://bun.com/"
        exit 1
    fi
    
    echo "Все зависимости установлены!"
    
    # Проверка .env файлов
    echo ""
    echo "Проверка конфигурационных файлов..."
    env_files=(
        "front/.env"
        "services/storage/.env"
        "services/medgemma/.env"
        "services/gateway/.env"
    )
    
    missing_files=()
    for file in "${env_files[@]}"; do
        if [ ! -f "$file" ]; then
            missing_files+=("$file")
        fi
    done
    
    if [ ${#missing_files[@]} -gt 0 ]; then
        echo "ВНИМАНИЕ: Отсутствуют следующие .env файлы:"
        for file in "${missing_files[@]}"; do
            echo "  - $file"
        done
        echo ""
        echo "Создайте их перед запуском!"
        read -p "Продолжить без них? (y/n) " continue
        if [ "$continue" != "y" ]; then
            exit 1
        fi
    fi
    
    # Запуск сервисов в фоне
    echo ""
    echo "=== Запуск сервисов ==="
    
    # Storage
    echo ""
    echo "[1/4] Запуск storage service..."
    cd services/storage
    uv run src/main.py &
    STORAGE_PID=$!
    cd ../..
    
    sleep 2
    
    # Medgemma
    echo "[2/4] Запуск medgemma service..."
    cd services/medgemma
    uv run src/main.py &
    MEDGEMMA_PID=$!
    cd ../..
    
    sleep 2
    
    # Gateway
    echo "[3/4] Запуск gateway service..."
    cd services/gateway
    uv run src/main.py &
    GATEWAY_PID=$!
    cd ../..
    
    sleep 2
    
    # Frontend
    echo "[4/4] Запуск frontend..."
    cd front
    if [ ! -d "node_modules" ]; then
        echo "Установка зависимостей frontend..."
        bun install
    fi
    if [ ! -d "build" ]; then
        echo "Сборка frontend..."
        bun run build
    fi
    cd build
    bun run index.js &
    FRONTEND_PID=$!
    cd ../..
    
    echo ""
    echo "=== Все сервисы запущены! ==="
    echo "Откройте браузер: http://localhost:3000"
    echo ""
    echo "PID процессов:"
    echo "  Storage: $STORAGE_PID"
    echo "  Medgemma: $MEDGEMMA_PID"
    echo "  Gateway: $GATEWAY_PID"
    echo "  Frontend: $FRONTEND_PID"
    echo ""
    echo "Для остановки нажмите Ctrl+C или выполните:"
    echo "  kill $STORAGE_PID $MEDGEMMA_PID $GATEWAY_PID $FRONTEND_PID"
    
    # Ожидание сигнала завершения
    trap "kill $STORAGE_PID $MEDGEMMA_PID $GATEWAY_PID $FRONTEND_PID 2>/dev/null; exit" INT TERM
    wait
}

start_docker() {
    echo ""
    echo "=== Запуск проекта через Docker ==="
    
    # Проверка Docker
    echo ""
    echo "Проверка Docker..."
    if ! check_command "docker"; then
        echo "ОШИБКА: Docker не установлен!"
        echo "Установите Docker: https://www.docker.com/"
        exit 1
    fi
    
    if ! check_command "docker-compose"; then
        echo "ОШИБКА: docker-compose не установлен!"
        exit 1
    fi
    
    echo "Docker найден!"
    
    # Проверка HUGGING_FACE_TOKEN
    if [ -z "$HUGGING_FACE_TOKEN" ]; then
        echo ""
        echo "ВНИМАНИЕ: Переменная окружения HUGGING_FACE_TOKEN не установлена!"
        echo "Установите токен Hugging Face:"
        echo "  export HUGGING_FACE_TOKEN='ваш_токен'"
        echo "Или получите токен здесь: https://huggingface.co/settings/tokens"
        echo ""
        read -p "Продолжить без токена? (y/n) " continue
        if [ "$continue" != "y" ]; then
            exit 1
        fi
    fi
    
    # Запуск Docker Compose
    echo ""
    echo "Запуск Docker Compose..."
    docker-compose up --build
}

# Главная логика
if [ "$NATIVE_MODE" = true ]; then
    start_native
else
    start_docker
fi

