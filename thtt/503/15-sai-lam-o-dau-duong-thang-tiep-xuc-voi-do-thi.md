---
layout: thtt_article
title: "Sai lầm ở đâu?: Đường thẳng tiếp xúc với đồ thị!"
slug: 15-sai-lam-o-dau-duong-thang-tiep-xuc-voi-do-thi
section: "Sai lầm ở đâu?"
author: "KIHIVI & Nguyễn Anh Vũ (GV THPT Nguyễn Bỉnh Khiêm, Hoài Ân, Bình Định)"
issue: 503
month: "05"
year: 2019
magazine_pages: "47"
pages: [49]
lang: vi
permalink: /thtt/503/15-sai-lam-o-dau-duong-thang-tiep-xuc-voi-do-thi/
---

<figure class="thtt-fig">
<img src="{{ '/public/thtt/503/photos/header-sai-lam-o-dau.webp' | relative_url }}" alt="Tiêu đề mục Sai lầm ở đâu?">
</figure>

## Giải đáp: Ai đúng! *(Đề đăng trên TH&TT số 499, tháng 1 năm 2019)*

**Phân tích.** Lời giải của cả *Hạnh* và *Phúc* đều sai. *Hạnh* mới chỉ trao thưởng cho *Hùng* và *Hậu* mà chưa trao cho 10 bạn còn lại; còn *Phúc* đã phân biệt phần thưởng cùng loại (trong khi các phần thưởng cùng loại giống hệt nhau).

**Lời giải đúng.** Có 12 phần thưởng gồm $x = 3$ phần (Toán–Lí), $y = 4$ phần (Toán–Hóa), $z = 5$ phần (Lí–Hóa). Nếu coi 12 phần thưởng phân biệt thì số cách trao cho Hùng và Hậu giống nhau rồi trao cho 10 bạn còn lại là $(A_3^2 + A_4^2 + A_5^2)\cdot 10!$. Chia cho các hoán vị giống nhau trong từng nhóm ($3!\,4!\,5!$), số cách trao thưởng là:

$$\frac{(A_3^2 + A_4^2 + A_5^2)\cdot 10!}{3!\,4!\,5!} = 7980 \text{ (cách)}.$$

*(Tuyên dương hai bạn giải đúng: Hà Thị Phương Mai và Lê Như Minh, 12 Toán 2, THPT chuyên Quốc học Huế.)*
— *KIHIVI*

## Kỳ này: Đường thẳng tiếp xúc với đồ thị!

Trong giờ ôn thi THPTQG, thầy giáo nêu bài toán: *Hai số thực $a, b$ thỏa mãn đường thẳng $(d): y = ax + b$ luôn tiếp xúc với đồ thị hàm số $(C): y = x^2 - (2m + 3)x + m^2 + 2m$ với mọi tham số thực $m$. Khẳng định nào đúng?*
A. $a + b = 0$. &emsp; B. $a - b = 0$. &emsp; C. $ab < 0$. &emsp; D. Không tồn tại $a, b$.

**Lời giải của bạn Hoài:** Điều kiện tiếp xúc là hệ $\begin{cases} a = 2x - (2m + 3) & (1) \\ ax + b = x^2 - (2m + 3)x + m^2 + 2m & (2) \end{cases}$ có nghiệm $x$ với mọi $m$. Thế (1) vào (2) được $x^2 = m^2 + 2m - b$ (3). Để (3) có nghiệm với mọi $m$ thì $(m + 1)^2 \ge b + 1, \forall m \Leftrightarrow b \le -1$. Khi đó $x = \pm\sqrt{m^2 + 2m - b}$, thế vào (1) được $a = \pm 2\sqrt{m^2 + 2m - b} - (2m + 3)$, thấy $a$ phụ thuộc vào $m$ (thử $m = 0$ và $m = -2$ ra giá trị khác nhau). Vậy không tồn tại $a, b$, chọn đáp án **D**.

*Các bạn thấy thế nào về lời giải trên?* *(Lưu ý: Khi $b = -1$ thì $\sqrt{m^2 + 2m + 1} = |m + 1|$, với mỗi $m$ có thể chọn dấu $\pm$ tùy theo $m$ sao cho $a = -1$ là hằng số!)*
— *Nguyễn Anh Vũ*
