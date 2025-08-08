#!/usr/bin/env python3
"""
사용자 인증 정보 암호화 관리 프로그램

이 프로그램은 그룹웨어 로그인 정보를 안전하게 암호화하여 저장하고 관리합니다.
모든 인증 정보는 Fernet 암호화를 사용하여 보안을 보장합니다.

Usage:
  python set_user_credential.py          # 새 사용자 등록
  python set_user_credential.py update  # 기존 사용자 정보 변경
"""

import sys
import json
import getpass
from typing import Dict, Optional, Union
from cryptography.fernet import Fernet
from pathlib import Path


class CredentialManager:
    """사용자 인증 정보를 암호화하여 관리하는 클래스"""
    
    def __init__(self, credential_file_path: Optional[Union[str, Path]] = None):
        """
        CredentialManager 초기화
        
        Args:
            credential_file_path: 인증 정보 파일 경로. None이면 현재 폴더의 user.credential 사용
        """
        if credential_file_path:
            self.credential_file = Path(credential_file_path)
        else:
            # 현재 폴더에 user.credential 파일 생성
            self.credential_file = Path("user.credential")
        
        # 디렉토리가 없으면 생성
        self.credential_file.parent.mkdir(parents=True, exist_ok=True)
    
    def generate_key(self) -> bytes:
        """새로운 암호화 키 생성"""
        return Fernet.generate_key()
    
    def encrypt_data(self, data: str, key: bytes) -> bytes:
        """
        데이터 암호화
        
        Args:
            data: 암호화할 문자열 데이터
            key: 암호화 키
            
        Returns:
            암호화된 바이트 데이터
        """
        f = Fernet(key)
        return f.encrypt(data.encode())
    
    def decrypt_data(self, encrypted_data: bytes, key: bytes) -> str:
        """
        데이터 복호화
        
        Args:
            encrypted_data: 복호화할 바이트 데이터
            key: 복호화 키
            
        Returns:
            복호화된 문자열 데이터
            
        Raises:
            ValueError: 복호화 실패 시
        """
        try:
            f = Fernet(key)
            return f.decrypt(encrypted_data).decode()
        except Exception as e:
            raise ValueError(f"복호화에 실패했습니다. 키가 올바른지 확인해주세요. 오류: {str(e)}")
    
    def _validate_user_input(self, user_id: str, password: str) -> bool:
        """
        사용자 입력 유효성 검사
        
        Args:
            user_id: 사용자 ID
            password: 사용자 비밀번호
            
        Returns:
            유효성 검사 통과 여부
        """
        if not user_id.strip():
            print("❌ 그룹웨어 아이디는 필수입니다.")
            return False
        
        if not password:
            print("❌ 접속 암호는 필수입니다.")
            return False
        
        return True
    
    def _save_encrypted_data(self, encrypted_data: bytes, encryption_key: bytes) -> bool:
        """
        암호화된 데이터를 파일에 저장
        
        Args:
            encrypted_data: 저장할 암호화된 데이터
            encryption_key: 암호화 키
            
        Returns:
            저장 성공 여부
        """
        try:
            with open(self.credential_file, 'wb') as f:
                f.write(encrypted_data)
            return True
        except Exception as e:
            print(f"❌ 파일 저장 실패: {str(e)}")
            return False
    
    def _display_encryption_key(self, encryption_key: bytes, is_new: bool = True) -> None:
        """
        암호화 키를 사용자에게 표시
        
        Args:
            encryption_key: 표시할 암호화 키
            is_new: 새로운 키인지 여부
        """
        key_type = "새로운 복호화 키" if is_new else "복호화 키"
        
        print("\n" + "="*80)
        print(f"🔑 {key_type}")
        print("="*80)
        print(f"{encryption_key.decode()}")
        print("="*80)
        
        if is_new:
            print("\n⚠️  중요: 위 새로운 복호화 키를 안전한 곳에 복사하여 저장해두세요!")
            print("   • 이전 키는 더 이상 사용할 수 없습니다.")
        else:
            print("\n⚠️  중요: 위 복호화 키를 안전한 곳에 복사하여 저장해두세요!")
        
        print("   • 이 키가 없으면 저장된 로그인 정보에 접근할 수 없습니다.")
        print("   • 다른 사람과 공유하지 마세요.")
        print("   • 키를 분실하면 로그인 정보를 복구할 수 없습니다.\n")
    
    def create_new_credential(self) -> None:
        """새 사용자 인증 정보 생성"""
        print("그룹웨어 로그인 정보를 입력해 주세요. 암호는 알아볼 수 없도록 암호화하며, 이를 풀 수 있는 복호화 키는 아래에 표시됩니다.\n")
        
        # 기존 파일 확인
        if self.credential_file.exists():
            print(f"❌ 사용자 정보가 이미 존재합니다. 변경하려면 'python set_user_credential.py update' 명령을 사용하세요.")
            return
        
        # 사용자 입력 받기
        user_id = input("1. 그룹웨어 아이디를 입력해주세요 : ").strip()
        user_password = getpass.getpass("2. 그룹웨어 접속 암호를 입력해주세요 : ")
        
        # 입력 유효성 검사
        if not self._validate_user_input(user_id, user_password):
            return
        
        # 데이터 구성
        credential_data = {
            "user_id": user_id,
            "user_password": user_password
        }
        
        # 암호화 키 생성 및 데이터 암호화
        encryption_key = self.generate_key()
        encrypted_data = self.encrypt_data(json.dumps(credential_data), encryption_key)
        
        # 파일 저장
        if self._save_encrypted_data(encrypted_data, encryption_key):
            print(f"\n✅ 그룹웨어 로그인 정보가 '{self.credential_file}' 파일에 암호화되어 저장되었습니다.")
            self._display_encryption_key(encryption_key, is_new=False)
    
    def _load_existing_credential(self) -> Optional[bytes]:
        """
        기존 인증 정보 로드
        
        Returns:
            로드된 인증 정보 또는 None (실패 시)
        """
        if not self.credential_file.exists():
            print("❌ 저장된 사용자 정보를 찾을 수 없습니다. 먼저 'python set_user_credential.py' 명령으로 정보를 생성해주세요.")
            return None
        
        try:
            with open(self.credential_file, 'rb') as f:
                encrypted_data = f.read()
            return encrypted_data
        except Exception as e:
            print(f"❌ 파일 읽기 실패: {str(e)}")
            return None
    
    def _decrypt_existing_data(self, encrypted_data: bytes, decryption_key: str) -> Optional[Dict[str, str]]:
        """
        기존 데이터 복호화
        
        Args:
            encrypted_data: 복호화할 데이터
            decryption_key: 복호화 키
            
        Returns:
            복호화된 인증 정보 또는 None (실패 시)
        """
        try:
            # 키를 바이트로 변환
            if isinstance(decryption_key, str):
                decryption_key = decryption_key.encode()
            
            decrypted_data = self.decrypt_data(encrypted_data, decryption_key)
            return json.loads(decrypted_data)
            
        except Exception as e:
            print(f"❌ 복호화 실패: {str(e)}")
            print("프로그램을 종료합니다.")
            return None
    
    def update_credential(self) -> None:
        """기존 사용자 인증 정보 변경"""
        # 기존 데이터 로드
        encrypted_data = self._load_existing_credential()
        if encrypted_data is None:
            return
        
        # 복호화 키 입력
        decryption_key = getpass.getpass("1. 해당 아이디의 복호화 키를 입력해 주세요 : ").strip()
        if not decryption_key:
            print("❌ 복호화 키는 필수입니다.")
            return
        
        # 기존 데이터 복호화
        credential_data = self._decrypt_existing_data(encrypted_data, decryption_key)
        if credential_data is None:
            return
        
        print(f"✅ 현재 사용자 ID: {credential_data['user_id']}")
        
        # 아이디 변경 여부 확인
        change_id = input("2. 아이디를 변경하시겠습니까? (y/N) : ").strip().lower()
        
        if change_id == 'y':
            new_id = input(f"   새로운 그룹웨어 아이디를 입력해 주세요 (현재: {credential_data['user_id']}) : ").strip()
            if new_id:
                credential_data['user_id'] = new_id
            else:
                print("❌ 아이디를 입력해주세요.")
                return
        
        # 새 암호 입력
        new_password = getpass.getpass("3. 변경하실 사용자의 새로운 암호를 입력해 주세요 : ")
        if not new_password:
            print("❌ 새 암호는 필수입니다.")
            return
        
        credential_data['user_password'] = new_password
        
        # 새로운 키로 암호화
        new_encryption_key = self.generate_key()
        new_encrypted_data = self.encrypt_data(json.dumps(credential_data), new_encryption_key)
        
        # 파일 업데이트
        if self._save_encrypted_data(new_encrypted_data, new_encryption_key):
            print(f"\n✅ 그룹웨어 로그인 정보가 업데이트되었습니다.")
            self._display_encryption_key(new_encryption_key, is_new=True)
    
    def load_credential(self, decryption_key: Union[str, bytes]) -> Dict[str, str]:
        """
        인증 정보 로드 (다른 프로그램에서 사용)
        
        Args:
            decryption_key: 복호화 키
            
        Returns:
            로드된 인증 정보
            
        Raises:
            FileNotFoundError: 인증 파일이 없을 때
            ValueError: 복호화 실패 시
        """
        if not self.credential_file.exists():
            raise FileNotFoundError("저장된 사용자 정보를 찾을 수 없습니다.")
        
        try:
            with open(self.credential_file, 'rb') as f:
                encrypted_data = f.read()
            
            if isinstance(decryption_key, str):
                decryption_key = decryption_key.encode()
            
            decrypted_data = self.decrypt_data(encrypted_data, decryption_key)
            return json.loads(decrypted_data)
            
        except Exception as e:
            raise ValueError(f"인증 정보 로드 실패: {str(e)}")


def print_usage() -> None:
    """사용법 출력"""
    print("사용법:")
    print("  python set_user_credential.py        # 새 사용자 등록")
    print("  python set_user_credential.py update # 기존 사용자 정보 변경")


def main() -> None:
    """메인 함수"""
    manager = CredentialManager()
    
    if len(sys.argv) == 1:
        # 새 사용자 생성
        manager.create_new_credential()
    elif len(sys.argv) == 2 and sys.argv[1] == "update":
        # 기존 사용자 변경
        manager.update_credential()
    else:
        print_usage()


if __name__ == "__main__":
    main()