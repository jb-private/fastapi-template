#!/usr/bin/env bash
set -Eeuo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
SCRIPT="${ROOT_DIR}/scripts/docker-run-health.sh"
TMP_DIR="$(mktemp -d)"
trap 'rm -rf "${TMP_DIR}"' EXIT

fail() {
  printf 'FAIL: %s\n' "$*" >&2
  exit 1
}

assert_contains() {
  local file=$1 expected=$2
  grep -Fq -- "${expected}" "${file}" || fail "${file} does not contain: ${expected}"
}

make_mocks() {
  local bin_dir=$1
  mkdir -p "${bin_dir}"

  cat >"${bin_dir}/docker" <<'MOCK'
#!/usr/bin/env bash
set -u
printf 'docker %s\n' "$*" >>"${MOCK_LOG}"
case "${1:-}" in
  info|build|run|rm|logs) exit 0 ;;
  inspect)
    if [[ "${2:-}" == "--format" ]]; then
      printf '%s\n' "${MOCK_INSPECT_VALUE:-true}"
      exit 0
    fi
    [[ "${MOCK_CONTAINER_EXISTS:-false}" == true ]]
    ;;
esac
MOCK

  cat >"${bin_dir}/curl" <<'MOCK'
#!/usr/bin/env bash
set -u
count=0
[[ -f "${MOCK_CURL_COUNT}" ]] && count=$(<"${MOCK_CURL_COUNT}")
count=$((count + 1))
printf '%s' "${count}" >"${MOCK_CURL_COUNT}"
printf 'curl %s\n' "$*" >>"${MOCK_LOG}"
((count >= ${MOCK_CURL_SUCCEED_AT:-1}))
MOCK

  cat >"${bin_dir}/sleep" <<'MOCK'
#!/usr/bin/env bash
printf 'sleep %s\n' "$*" >>"${MOCK_LOG}"
MOCK

  chmod +x "${bin_dir}/docker" "${bin_dir}/curl" "${bin_dir}/sleep"
}

run_success_test() {
  local case_dir="${TMP_DIR}/success" bin_dir="${TMP_DIR}/success/bin"
  mkdir -p "${case_dir}"
  make_mocks "${bin_dir}"

  MOCK_LOG="${case_dir}/calls.log" MOCK_CURL_COUNT="${case_dir}/curl-count" \
  MOCK_CONTAINER_EXISTS=true MOCK_CURL_SUCCEED_AT=2 PATH="${bin_dir}:${PATH}" \
  IMAGE_NAME=fastapi-test:local CONTAINER_NAME=fastapi-test HOST_PORT=18000 \
  DATABASE_URL=postgresql+asyncpg://app:app@db:5432/app \
  HEALTH_RETRIES=4 HEALTH_INTERVAL_SECONDS=0 \
    "${SCRIPT}" >"${case_dir}/stdout" 2>"${case_dir}/stderr"

  assert_contains "${case_dir}/calls.log" 'docker rm -f fastapi-test'
  assert_contains "${case_dir}/calls.log" 'docker build -t fastapi-test:local .'
  assert_contains "${case_dir}/calls.log" 'docker run -d --name fastapi-test -e DATABASE_URL=postgresql+asyncpg://app:app@db:5432/app -p 18000:8000 fastapi-test:local'
  assert_contains "${case_dir}/calls.log" 'curl --fail --silent --show-error http://localhost:18000/health'
  assert_contains "${case_dir}/stdout" 'Health check passed: http://localhost:18000/health'
}

run_failure_test() {
  local case_dir="${TMP_DIR}/failure" bin_dir="${TMP_DIR}/failure/bin"
  mkdir -p "${case_dir}"
  make_mocks "${bin_dir}"

  if MOCK_LOG="${case_dir}/calls.log" MOCK_CURL_COUNT="${case_dir}/curl-count" \
    MOCK_CURL_SUCCEED_AT=99 PATH="${bin_dir}:${PATH}" HEALTH_RETRIES=2 \
    HEALTH_INTERVAL_SECONDS=0 "${SCRIPT}" >"${case_dir}/stdout" 2>"${case_dir}/stderr"; then
    fail 'health failure must return non-zero'
  fi

  assert_contains "${case_dir}/calls.log" 'docker logs fastapi-template'
  assert_contains "${case_dir}/stderr" 'Health check failed after 2 attempts'
}

run_success_test
run_failure_test
printf 'PASS: fastapi docker-run-health tests\n'
