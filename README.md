# 로또 6/45 분석

매주 GitHub가 동행복권에서 당첨번호를 자동으로 받아 `data/lotto.json`에 저장하고,
`index.html` 페이지는 열 때마다 그 데이터를 자동으로 불러옵니다.

## 처음 한 번 설정 (10분 정도)

1. **저장소 만들기**: github.com에 로그인 → 오른쪽 위 `+` → `New repository`
   - Repository name: `lotto` (다른 이름도 됩니다)
   - **Public** 선택 (무료 계정에서 페이지 주소를 쓰려면 공개여야 합니다. 저장되는 건 공개된 당첨번호뿐입니다)
   - `Create repository`
2. **파일 올리기**: 새 저장소 화면의 `uploading an existing file` 링크 클릭
   → 압축을 푼 폴더 **안의** 파일과 폴더(`index.html`, `README.md`, `scripts`, `.github`)를 모두 끌어다 놓기
   → `Commit changes`
   - `.github` 폴더가 꼭 같이 올라가야 자동 수집이 됩니다.
3. **페이지 켜기**: 저장소의 `Settings` → 왼쪽 `Pages`
   → Source: `Deploy from a branch`, Branch: `main`, 폴더 `/ (root)` → `Save`
4. **첫 수집 실행**: 저장소의 `Actions` 탭 → (사용 확인 버튼이 나오면 누르기)
   → 왼쪽 `로또 데이터 수집` → 오른쪽 `Run workflow` → `Run workflow`
   - 1~2분 뒤 초록색 체크가 뜨고 `data/lotto.json` 파일이 생기면 성공입니다.
5. **열기**: 몇 분 뒤 `https://exep110.github.io/lotto/` 주소로 접속합니다.
   휴대폰에서도 열리니 즐겨찾기해 두세요.

## 이후

- 매주 토요일 21:13, 일요일·월요일 09:13(한국 시간)에 자동으로 새 회차를 받습니다.
- 페이지를 열면 최신 데이터가 자동으로 반영됩니다. 붙여넣기는 필요 없습니다.
- 수집이 실패하면 GitHub가 가입 이메일로 알려줍니다. `Actions` 탭에서 빨간 표시를 눌러
  오류 내용을 확인할 수 있습니다.

## 내 컴퓨터의 lotto.html

최신 `lotto.html`에는 아래 주소가 이미 들어 있어, 내 컴퓨터에서 열어도 자동으로 최신 데이터를 받습니다.

```
const DATA_URLS = ["data/lotto.json", "https://exep110.github.io/lotto/data/lotto.json"];
```
