# [기존 데이터] 계좌 목록
accounts_raw = [
    {"owner": "홍길동", "acc_num": "1001", "balance": 10000}, # 잔액 1만원
    {"owner": "이순신", "acc_num": "1002", "balance": 50000}, # 잔액 5만원
    {"owner": "장보고", "acc_num": "1003", "balance": 0},     # 잔액 0원
]


#### ✅ 미션 1. `Account` (계좌) 클래스 설계

# 가장 중요한 기본 단위입니다.
# * **속성(`__init__`)**: `owner`(예금주), `acc_num`(계좌번호), `balance`(잔액)
# * **기능 1 (`deposit`)**: 입금 기능
# * 금액(`amount`)을 입력받아 잔액에 더합니다.
# * "oooo원 입금 완료. 잔액: oooo원" 출력.
# * **기능 2 (`withdraw`)**: 출금 기능
# * 금액(`amount`)을 입력받습니다.
# * **(중요)** 잔액이 출금하려는 금액보다 **많거나 같아야만** 뺄 수 있습니다.
# * 잔액 부족 시: "잔액이 부족합니다." 출력. (출금 실패)
# * 성공 시: 잔액을 차감하고 "oooo원 출금 완료." 출력.
class Account :
    def __init__(self,owner,acc_num,balance) :#기능초기화
        self.owner =owner 
        self.acc_num = acc_num
        self.balance = balance 
    
    def deposit(self,amount) :
        self.balance = self.balance + amount 
        return print(f"{amount}원 입금완료 잔액 {self.balance}원")
    def withdraw(self,amount):
        if self.balance >= amount :
            self.balance = self.balance - amount
            print(f"{amount}원 출금완료")
        else :
            print("잔액이 부족합니다")    

#### 🔥 [NEW] 미션 2. 객체 간 상호작용 (`transfer`)
# **여기가 핵심입니다.** 내 계좌 객체 안에서 **다른 계좌 객체**로 돈을 보냅니다.
# `Account` 클래스 안에 메서드를 추가하세요.
    def transfer(self,targe_account,amount) :
        self.withdraw(amount) True
# * **기능 3 (`transfer`)**: 이체 기능
# * **매개변수**: `target_account`(돈 받을 **상대방 객체**), `amount`(보낼 금액)
# * **로직 (순서 중요!)**:
# 1. 내 통장에서 돈을 뺀다. (`self.withdraw(amount)` 활용)
# 2. (만약 출금이 성공했다면) 상대방 통장에 돈을 넣는다. (`target_account.deposit(amount)` 활용)
# 3. "OOO님에게 OOO원 이체 성공!" 출력.


* *(팁: `withdraw` 함수가 성공했는지 실패했는지 알기 위해, `withdraw`가 `True`나 `False`를 반환하게 수정하면 더 좋습니다.)*


#### ✅ 미션 3. `Bank` (매니저) 클래스

* **속성**: 계좌 리스트를 관리합니다.
* **기능**: `acc_num`(계좌번호)를 입력하면 해당 **계좌 객체**를 찾아주는 기능 (`find_account`).

---

#### ✅ 미션 4. 시뮬레이션 (직접 코드 짜기)

1. Raw Data를 `Account` 객체 리스트로 변환하세요. (이관 작업)
2. `Bank` 매니저에게 리스트를 맡기세요.
3. **'홍길동(1001)'** 계좌와 **'이순신(1002)'** 계좌를 찾아서 변수에 담으세요.
4. **홍길동**이 **이순신**에게 **3000원**을 이체해보세요. (`transfer` 사용)
* 결과: 홍길동 잔액 7000원, 이순신 잔액 53000원이 되어야 함.


5. **장보고(잔액 0원)**가 **홍길동**에게 **100만원** 이체를 시도해보세요. (잔액 부족으로 실패해야 함)

---

천천히 하나씩 작성해서 보여주세요! 틀려도 괜찮습니다. 코드를 짜보는 게 중요합니다! 🚀