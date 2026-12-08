---
layout: post
title: "Giải hệ hai phương trình bậc nhất hai ẩn"
chapter: '25'
order: 3
lang: vi
categories:
- chapter25
lesson_type: required
excerpt: "Hai phương pháp giải đại số hệ hai phương trình bậc nhất hai ẩn: phương pháp thế và phương pháp cộng đại số."
---

Vẽ đồ thị giúp ta nhìn thấy giao điểm bằng mắt, nhưng khi nghiệm là phân số như $\left(\dfrac{7}{11}; -\dfrac{3}{11}\right)$ thì đo trên giấy không thể chính xác tuyệt đối. Hai kĩ thuật đại số — **phương pháp thế** và **phương pháp cộng đại số** — sẽ khử bớt một ẩn để giải chính xác mọi hệ phương trình.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- giải hệ hai phương trình bậc nhất hai ẩn bằng **phương pháp thế**;
- giải hệ bằng **phương pháp cộng đại số** (cân bằng hệ số rồi cộng hoặc trừ hai vế);
- nhận biết nhanh trường hợp vô nghiệm ($0x = c \neq 0$) hoặc vô số nghiệm ($0x = 0$) trong quá trình giải.

</div>

## Phương pháp thế

1. Từ một phương trình (chọn ẩn có hệ số bằng $1$ hoặc $-1$), rút một ẩn theo ẩn kia (ví dụ $y = ax + b$).
2. **Thế** biểu thức đó vào phương trình còn lại để được phương trình chỉ còn $1$ ẩn.
3. Giải phương trình $1$ ẩn đó rồi thay ngược lại tìm ẩn kia.

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Phương pháp thế).** Giải hệ: $\begin{cases} x - 2y = 1 \\ 3x + y = 10. \end{cases}$

- Từ phương trình (1): $x = 2y + 1$.
- Thế vào phương trình (2): $3(2y + 1) + y = 10 \iff 7y + 3 = 10 \iff 7y = 7 \iff y = 1$.
- Thay $y = 1$ vào $x = 2y + 1 \implies x = 3$. Vậy hệ có nghiệm duy nhất $(3; 1)$.
</div>

## Phương pháp cộng đại số

1. Nhân hai vế của mỗi phương trình với một số thích hợp (nếu cần) sao cho hệ số của cùng một ẩn ở hai phương trình **bằng nhau** hoặc **đối nhau**.
2. **Cộng** (nếu hệ số đối nhau) hoặc **trừ** (nếu hệ số bằng nhau) từng vế hai phương trình để khử mất ẩn đó.

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Cộng đại số).** Giải hệ: $\begin{cases} 2x + 3y = 13 \\ 3x - 2y = 0. \end{cases}$

- Nhân phương trình (1) với $2$ và phương trình (2) với $3$ để hệ số của $y$ là $6$ và $-6$:
  $$\begin{cases} 4x + 6y = 26 \\ 9x - 6y = 0. \end{cases}$$
- Cộng từng vế hai phương trình: $13x = 26 \implies x = 2$.
- Thay $x = 2$ vào $3x - 2y = 0 \implies 6 - 2y = 0 \implies y = 3$. Vậy nghiệm là $(2; 3)$.
</div>

## Bài tập

**Bài tập 1 (Nhận biết).** Giải hệ bằng phương pháp cộng đại số: $\begin{cases} x + y = 7 \\ x - y = 3. \end{cases}$

<details>
<summary>Đáp án</summary>

Cộng từng vế: $2x = 10 \implies x = 5$. Suy ra $y = 7 - 5 = 2$. Nghiệm là $(5; 2)$.

</details>

**Bài tập 2 (Thông hiểu).** Giải hệ bằng phương pháp thế hoặc cộng: $\begin{cases} 3x + 2y = 12 \\ 5x - 3y = 1. \end{cases}$

<details>
<summary>Đáp án</summary>

Nhân (1) với $3$, (2) với $2$: $\begin{cases} 9x + 6y = 36 \\ 10x - 6y = 2 \end{cases} \implies 19x = 38 \implies x = 2$.
Thay vào (1): $6 + 2y = 12 \implies y = 3$. Nghiệm của hệ là $(2; 3)$.

</details>

**Bài tập 3 (Vận dụng).** Tìm giá trị của $a, b$ để đường thẳng $y = ax + b$ đi qua hai điểm $A(1; 4)$ và $B(-2; -5)$.

<details>
<summary>Đáp án</summary>

Thay toạ độ $A$ và $B$ vào $y = ax + b$: $\begin{cases} a + b = 4 \\ -2a + b = -5. \end{cases}$
Trừ từng vế (1) cho (2): $3a = 9 \implies a = 3$. Suy ra $b = 4 - 3 = 1$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Phương pháp thế** rất nhanh khi có ẩn mang hệ số $1$ hoặc $-1$.
- **Phương pháp cộng đại số** nhân cân bằng hệ số rồi cộng/trừ vế theo vế.
- Trong khoá **Đại số tuyến tính**, phương pháp này được tổng quát hoá thành phép khử Gauss cho hệ $n$ ẩn!
</div>
