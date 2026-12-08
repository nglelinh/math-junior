---
layout: post
title: "Hoán vị, chỉnh hợp và tổ hợp"
chapter: '40'
order: 2
lang: vi
categories:
- chapter40
lesson_type: required
excerpt: "Công thức tính hoán vị P_n, chỉnh hợp A_n^k, tổ hợp C_n^k và cách phân biệt có xếp thứ tự hay không."
---

Có $10$ bạn học sinh: nếu chọn $3$ bạn xếp vào $3$ chức vụ **Lớp trưởng, Lớp phó, Thủ quỹ** (có phân biệt thứ tự vai trò) thì số cách khác hẳn với việc chỉ chọn một **nhóm $3$ bạn** đi trực nhật (không phân biệt thứ tự)! Ba công thức đếm **hoán vị, chỉnh hợp, tổ hợp** giải quyết trọn vẹn bài toán chọn và sắp xếp này.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- phân biệt chính xác **hoán vị ($P_n$)**, **chỉnh hợp ($A_n^k$)** và **tổ hợp ($C_n^k$)**;
- tính thành thạo công thức giai thừa $n!$, $A_n^k$ và $C_n^k$;
- vận dụng vào bài toán chọn nhóm, lập số và hình học đếm (số đoạn thẳng, số tam giác).

</div>

## Ba công thức đếm cơ bản

Cho tập $A$ gồm $n$ phần tử ($n \ge 1$):

<div class="textbook-theorem" markdown="1">
**Định nghĩa 1 (Hoán vị, Chỉnh hợp, Tổ hợp).**
1. **Hoán vị ($P_n$):** Sắp xếp **tất cả** $n$ phần tử theo một thứ tự:
   $$P_n = n! = 1 \cdot 2 \cdot \ldots \cdot n \qquad (\text{quy ước } 0! = 1).$$
2. **Chỉnh hợp ($A_n^k$, $1 \le k \le n$):** Chọn $k$ phần tử từ $n$ phần tử và **sắp xếp theo thứ tự**:
   $$A_n^k = \dfrac{n!}{(n - k)!} = n(n - 1)\cdots(n - k + 1).$$
3. **Tổ hợp ($C_n^k$, $0 \le k \le n$):** Chọn ra một tập con $k$ phần tử từ $n$ phần tử (**không quan tâm thứ tự**):
   $$C_n^k = \dfrac{n!}{k!(n - k)!} = \dfrac{A_n^k}{k!}.$$
</div>

<div class="content-box insight-box textbook-block" markdown="1">
**Mẹo phân biệt trong $3$ giây:**
- Chọn hết $n$ phần tử rồi xếp hàng $\to$ **Hoán vị ($P_n$)**.
- Chọn $k$ phần tử **có phân biệt thứ tự** (chức vụ, giải nhất-nhì-ba, lập số) $\to$ **Chỉnh hợp ($A_n^k$)**.
- Chọn $k$ phần tử **không phân biệt thứ tự** (chọn tổ, chọn bi, nối đoạn thẳng) $\to$ **Tổ hợp ($C_n^k$)**.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Một tổ có $6$ nam và $4$ nữ. Có bao nhiêu cách chọn một đội văn nghệ gồm $5$ bạn sao cho có đúng $3$ nam và $2$ nữ?

- Chọn $3$ nam từ $6$ nam (không xếp thứ tự): $C_6^3 = 20$ cách.
- Chọn $2$ nữ từ $4$ nữ: $C_4^2 = 6$ cách.
Theo quy tắc nhân, số cách chọn đội là: $20 \cdot 6 = 120$ cách.
</div>

## Bài tập

**Bài tập 1 (Nhận biết).** Có bao nhiêu cách xếp $5$ quyển sách khác nhau thành một hàng ngang trên kệ?

<details>
<summary>Đáp án</summary>

Hoán vị $5$ phần tử: $P_5 = 5! = 120$ cách.

</details>

**Bài tập 2 (Thông hiểu).** Trên đường tròn cho $8$ điểm phân biệt. Hỏi vẽ được bao nhiêu tam giác có $3$ đỉnh lấy từ $8$ điểm đó?

<details>
<summary>Đáp án</summary>

Không có $3$ điểm nào trên đường tròn thẳng hàng, cứ chọn $3$ điểm bất kì không phân biệt thứ tự sẽ tạo thành $1$ tam giác: $C_8^3 = \dfrac{8 \cdot 7 \cdot 6}{6} = 56$ tam giác.

</details>

**Bài tập 3 (Vận dụng).** Một giải bóng đá có $10$ đội tham gia thi đấu vòng tròn một lượt (hai đội bất kì gặp nhau đúng $1$ trận). Tính tổng số trận đấu của giải.

<details>
<summary>Đáp án</summary>

Mỗi trận đấu là một cách chọn $2$ đội từ $10$ đội (không phân biệt thứ tự): $C_{10}^2 = \dfrac{10 \cdot 9}{2} = 45$ trận.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Có thứ tự:** $P_n = n!$ (lấy hết) hoặc $A_n^k$ (lấy $k$ trong $n$).
- **Không thứ tự:** $C_n^k = \dfrac{n!}{k!(n-k)!}$ (tính chất đối xứng: $C_n^k = C_n^{n-k}$).
</div>
