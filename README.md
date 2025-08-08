# 사용자 인증 정보 관리 프로그램
## 📢 알림
본 프로그램은 ① 사람이 기본 기능 개발, ② Opus 4.1의 1차 refactorying, ③ GPT-5의 2차 refactorying을 거쳐 완성되었습니다. (2025년 8월 6일 GPT-5 출시되었으며, cursor에서 GPT-5를 무료로 무한 제공하는 동안 작성하였습니다.)

## 📦 상품 설명
본 프로그램은 업무자동화 시 로그인을 해야만 하는 경우 사용자 정보(특히 암호)를 직접 노출하지 위해 작성한 프로그램입니다. 현재 버전은 라온피플 그룹웨어 사용자 ID와 암호를 입력받도록 해 두었으나, 이를 응용하여 다른 사이트 로그인 credential encryptor로 활용하실 수 있습니다.

작동 방식은 CLI mode에서 사용자의 ID와 PW 정보를 입력 받고 이를 암호화한 뒤, 사용자에게 decryption key를 전달합니다. 사용자의 정보는 user.credential 파일에 저장됩니다.

![사용자 인증 정보 생성 완료](img_manual/user_credential_created.png)

사용자는 decryption key를 사용하여 로그인하고자 하는 사이트의 로그인 정보를 안전하게 불러와 자동화를 진행할 수 있고, 이 과정에서 Web-browser의 network 관련 API 정보에 사용자의 정보가 나타나지 않도록 하는 방식을 차용하여 보안을 강화할 수 있습니다.

## 🔐 보안 특징

- **Fernet 암호화**: 모든 인증 정보는 강력한 Fernet 암호화로 보호됩니다. Fernet은 AES-128-CBC 암호화를 사용하며, 256비트 키를 이용하기 떄문에 매우 강력한 암호화가 걸려 있습니다.
- **키 기반 복호화**: 암호화 키 없이는 저장된 정보에 접근할 수 없습니다. 키 길이는 256비트(32바이트)로 고정되어 있어 최적의 길이라 볼 수 있습니다.
- **안전한 입력**: 사용자가 비밀번호는 화면에 표시되지 않습니다. 입력 시 정확한 정보를 입력해야 합니다.

## 📋 구동에 필요한 요구사항

### Python 버전
- Python 3.6 이상

### 가상환경 설정 (권장)
프로젝트를 안전하게 실행하기 위해 가상환경을 사용하는 것을 권장합니다:

#### 1. 가상환경 생성
```bash
# Python 3.6 이상에서 가상환경 생성
python -m venv venv

# 또는 Python 3.8+ 사용 시
python3 -m venv venv

# WSL 환경에서 오류 발생 시
python3 -m venv venv --without-pip
```

#### 2. 가상환경 활성화
```bash
# Windows
venv\Scripts\activate

# macOS/Linux
source venv/bin/activate
```

#### 3. 가상환경 비활성화
```bash
deactivate
```

### 필요한 패키지 설치
가상환경이 활성화된 상태에서 필요한 패키지를 설치합니다:

```bash
pip install cryptography
```

### 전체 설치 과정 예시
```bash
# 1. 프로젝트 폴더로 이동
cd your-project-folder

# 2. 가상환경 생성
python -m venv venv

# 3. 가상환경 활성화
# Windows: venv\Scripts\activate
# macOS/Linux: source venv/bin/activate

# 4. 필요한 패키지 설치
pip install cryptography

# 5. 프로그램 실행
python set_user_credential.py
```

### WSL 환경에서의 설치 과정
```bash
# 1. 프로젝트 폴더로 이동
cd your-project-folder

# 2. 가상환경 생성 (--without-pip 옵션 사용)
python3 -m venv venv --without-pip

# 3. 가상환경 활성화
source venv/bin/activate

# 4. pip 수동 설치 (임시 파일, 설치 후 삭제 가능)
curl https://bootstrap.pypa.io/get-pip.py -o get-pip.py
python get-pip.py
rm get-pip.py  # 설치 완료 후 임시 파일 삭제

# 5. 필요한 패키지 설치
pip install cryptography

# 6. 프로그램 실행
python set_user_credential.py
```

### 시스템 Python 직접 사용 (가상환경 없이)
```bash
# 시스템에 cryptography가 설치되어 있는 경우
python3 set_user_credential.py
```

## 🚀 사용법

### 1. 새 사용자 등록
처음 사용하는 경우 그룹웨어 로그인 정보를 등록합니다:

```bash
python set_user_credential.py
```

프로그램이 다음 정보를 요청합니다:
1. 그룹웨어 아이디
2. 그룹웨어 접속 암호

등록이 완료되면:
- `user.credential` 파일이 현재 폴더에 생성됩니다
- 복호화 키가 화면에 표시됩니다

### 2. 기존 사용자 정보 변경
등록된 사용자 정보를 변경하려면:

```bash
python set_user_credential.py update
```

변경 과정:
1. 기존 복호화 키 입력
2. 아이디 변경 여부 선택 (선택사항)
3. 새로운 암호 입력

## ⚠️ 중요 주의사항

### 복호화 키 관리
- **복호화 키를 안전한 곳에 저장하세요**
- 키를 분실하면 저장된 로그인 정보에 접근할 수 없습니다
- 다른 사람과 키를 공유하지 마세요

### 파일 관리
- `user.credential` 파일을 안전한 곳에 보관하세요
- 파일이 손상되면 저장된 정보를 복구할 수 없습니다

## 📁 파일 구조

```
프로젝트 폴더/
├── set_user_credential.py    # 메인 프로그램
├── user.credential          # 암호화된 인증 정보 (자동 생성)
├── README.md               # 이 파일
├── venv/                   # 가상환경 폴더 (자동 생성)
│   ├── Scripts/           # Windows 실행 파일
│   ├── bin/               # macOS/Linux 실행 파일
│   └── Lib/               # Python 라이브러리
└── requirements.txt        # 의존성 파일 (선택사항)
```

## 🔧 프로그램 구조

### 주요 클래스: `CredentialManager`

#### 주요 메서드:
- `create_new_credential()`: 새 사용자 등록
- `update_credential()`: 기존 사용자 정보 변경
- `load_credential()`: 다른 프로그램에서 인증 정보 로드

#### 보안 메서드:
- `generate_key()`: 암호화 키 생성
- `encrypt_data()`: 데이터 암호화
- `decrypt_data()`: 데이터 복호화

## 💡 사용 예시

### 다른 프로그램에서 인증 정보 사용하기

```python
from set_user_credential import CredentialManager

# CredentialManager 인스턴스 생성
manager = CredentialManager()

# 저장된 복호화 키 (사용자가 안전하게 보관한 키)
decryption_key = "your_decryption_key_here"

try:
    # 인증 정보 로드
    credentials = manager.load_credential(decryption_key)
    
    # 사용자 정보 사용
    user_id = credentials['user_id']
    user_password = credentials['user_password']
    
    print(f"사용자 ID: {user_id}")
    
except FileNotFoundError:
    print("저장된 사용자 정보를 찾을 수 없습니다.")
except ValueError as e:
    print(f"복호화 실패: {e}")
```

## 🛠️ 문제 해결

### 일반적인 문제들

#### 1. "저장된 사용자 정보를 찾을 수 없습니다"
- `user.credential` 파일이 현재 폴더에 있는지 확인하세요
- 먼저 `python set_user_credential.py`로 사용자 정보를 등록하세요

#### 2. "복호화에 실패했습니다"
- 복호화 키가 정확한지 확인하세요
- 키에 공백이나 특수문자가 포함되지 않았는지 확인하세요

#### 3. "cryptography 모듈을 찾을 수 없습니다"
```bash
# 가상환경이 활성화되어 있는지 확인
# 터미널/명령 프롬프트에 (venv)가 표시되어야 합니다

# 패키지 설치
pip install cryptography
```

#### 4. "python 명령을 찾을 수 없습니다"
```bash
# Python이 설치되어 있는지 확인
python --version

# 또는 Python 3를 명시적으로 사용
python3 --version

# 가상환경 생성 시
python3 -m venv venv
```

#### 5. 가상환경 활성화가 안 되는 경우
```bash
# Windows에서 PowerShell 사용 시
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
venv\Scripts\Activate.ps1

# 또는 cmd 사용
venv\Scripts\activate.bat
```

#### 6. WSL 환경에서 가상환경 생성 오류
WSL에서 `ensurepip` 오류가 발생하는 경우:

```bash
# 1. --without-pip 옵션으로 가상환경 생성
python3 -m venv venv --without-pip

# 2. 가상환경 활성화
source venv/bin/activate

# 3. pip 수동 설치 (임시 파일, 설치 후 삭제 가능)
curl https://bootstrap.pypa.io/get-pip.py -o get-pip.py
python get-pip.py
rm get-pip.py  # 설치 완료 후 임시 파일 삭제

# 4. 필요한 패키지 설치
pip install cryptography
```

또는 시스템 Python을 직접 사용:
```bash
# 가상환경 없이 시스템 Python 사용
python3 set_user_credential.py
```

## 📞 지원

문제가 발생하거나 질문이 있으시면:
1. 이 README 파일을 다시 확인해보세요
2. Python 버전이 3.6 이상인지 확인하세요 (`python --version`)
3. 가상환경이 올바르게 설정되어 있는지 확인하세요
4. 필요한 패키지가 설치되어 있는지 확인하세요 (`pip list`)
5. 가상환경이 활성화되어 있는지 확인하세요 (터미널에 `(venv)` 표시)

## 🔄 버전 정보

- **버전**: 1.0.0
- **Python 호환성**: 3.6+
- **주요 기능**: 사용자 인증 정보 암호화 저장 및 관리

## 🔐 암호화 보안 수준

### 사용된 암호화 기술
- **Fernet**: Python cryptography 라이브러리의 대칭키 암호화 구현
- **AES-128-CBC**: 128비트 AES 블록 암호화 (CBC 모드)
- **HMAC-SHA256**: 메시지 인증 코드 (무결성 검증)
- **키 길이**: 256비트 (32바이트) - Base64 인코딩 시 44문자

### 보안 수준 분석
```
암호화 알고리즘: AES-128-CBC
키 길이: 256비트 (32바이트)
키 공간: 2^256 ≈ 1.16 × 10^77 개의 가능한 키
메시지 인증: HMAC-SHA256
타임스탬프: 재생 공격 방지
```

### 보안 강점
- ✅ **AES-128**: 미국 NIST에서 승인한 표준 암호화 알고리즘
- ✅ **256비트 키**: 현재 기술로는 브루트포스 공격이 불가능
- ✅ **HMAC**: 메시지 무결성 보장 (변조 감지)
- ✅ **타임스탬프**: 재생 공격 방지
- ✅ **Fernet 표준**: 검증된 암호화 라이브러리 사용

### 키 관리 권장사항
1. **안전한 저장**: 복호화 키를 안전한 곳에 보관
2. **정기 순환**: 주기적으로 키 변경 (`python set_user_credential.py update`)
3. **접근 제한**: 키에 대한 접근 권한 제한
4. **백업**: 키의 안전한 백업 보관

### 참고 자료
- [Fernet (cryptography)](https://cryptography.io/en/latest/fernet/)
- [AES 암호화 표준](https://nvlpubs.nist.gov/nistpubs/FIPS/NIST.FIPS.197.pdf)
- [HMAC-SHA256](https://tools.ietf.org/html/rfc2104)
- [Python cryptography 라이브러리](https://cryptography.io/)

---

**⚠️ 보안 경고**: 이 프로그램은 민감한 정보를 다루므로, 사용 시 보안에 주의하시기 바랍니다. 