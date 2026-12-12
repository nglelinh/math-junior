---
layout: thtt_article
title: "Sai lầm ở đâu?: Phương trình tương đương! & Ai đúng!"
slug: 15-sai-lam-o-dau-phuong-trinh-tuong-duong
section: "Sai lầm ở đâu?"
author: "KIHIVI & Nguyễn Văn Xá"
issue: 499
month: "01"
year: 2019
magazine_pages: "47"
pages: [59]
lang: vi
permalink: /thtt/499/15-sai-lam-o-dau-phuong-trinh-tuong-duong/
---

<figure class="thtt-fig">
<img src="{{ '/public/thtt/499/photos/header-sai-lam-o-dau.webp' | relative_url }}" alt="Mục Sai lầm ở đâu?">
</figure>

### GIẢI ĐÁP: PHƯƠNG TRÌNH TƯƠNG ĐƯƠNG!

*(Đề đăng trên TH&TT số 495, tháng 9 năm 2018)*

**Phân tích.** Hai phương trình được gọi là tương đương nếu chúng có cùng tập nghiệm. Do đó, lời giải của bạn Hương còn thiếu trường hợp cả hai phương trình (1), (2) cùng vô nghiệm (khi đó không nhất thiết các hệ số tương ứng của chúng tỉ lệ).

**Lời giải đúng.** Hai phương trình

$$x^2 - 3x - a - 2 = 0 \quad (1), \qquad x^2 + ax + 1 = 0 \quad (2)$$

tương đương khi và chỉ khi hai bộ số $(1; -3; -a - 2)$ và $(1; a; 1)$ tỉ lệ hoặc cả hai phương trình cùng vô nghiệm. Ta xét các trường hợp sau đây:

- **TH1:** Các hệ số tương ứng của hai phương trình tỉ lệ $\Leftrightarrow \begin{cases} -3 = a \\ -a - 2 = 1 \end{cases} \Leftrightarrow a = -3$.
- **TH2:** Cả hai phương trình cùng vô nghiệm

$$\Leftrightarrow \begin{cases} (-3)^2 - 4(-a - 2) < 0 \\ a^2 - 4 < 0 \end{cases} \Leftrightarrow \begin{cases} 17 + 4a < 0 \\ a^2 - 4 < 0 \end{cases} \Leftrightarrow \begin{cases} a < -\dfrac{17}{4} \\ -2 < a < 2 \end{cases}$$

(hệ này vô nghiệm). Vậy $a = -3$ là giá trị cần tìm.

*Nhận xét.* Các bạn tham gia giải bài này ở Hưng Yên, Thừa Thiên Huế, Bến Tre, Sóc Trăng đều phát hiện đúng sai lầm và đưa ra lời giải chính xác. — *KIHIVI*

### AI ĐÚNG!

Trong phần ôn tập về Tổ hợp – Xác suất có bài toán:

*"Thầy Hoàng Ngọc Hiền trao thưởng cho các bạn học sinh lớp 11A15 đạt kết quả cao trong kì thi Kiểm tra chất lượng lần 1, phần thưởng gồm $7$ quyển sách môn Toán giống nhau, $8$ quyển sách môn Vật lí giống nhau, $9$ quyển sách môn Hóa học giống nhau. Số học sinh được nhận thưởng là $12$ bạn, trong đó có bạn Hùng và bạn Hậu, mỗi bạn được nhận ngẫu nhiên đúng $2$ quyển sách thuộc $2$ môn khác nhau. Hỏi có bao nhiêu cách trao thưởng cho các bạn học sinh sao cho Hùng và Hậu nhận được phần thưởng giống nhau?"*

Bạn *Hạnh* và *Phúc* có lời giải đầu tiên cho bài toán này.

**Lời giải của bạn Hạnh:** Số phần thưởng là $12$, mỗi phần thưởng gồm $2$ quyển sách thuộc $2$ môn khác nhau. Gọi $x$ là số phần thưởng gồm $1$ quyển sách môn Toán và $1$ quyển sách môn Vật lí; $y$ là số phần thưởng gồm $1$ quyển sách môn Toán và $1$ quyển sách môn Hóa học; $z$ là số phần thưởng gồm $1$ quyển sách môn Vật lí và $1$ quyển sách môn Hóa học. Ta có $x + y + z = 12$, $x + y = 7$, $x + z = 8$, $y + z = 9$. Tính được $x = 3, y = 4, z = 5$. Có $C_3^2$ cách trao cho Hùng và Hậu phần thưởng gồm $1$ quyển sách môn Toán và $1$ quyển sách môn Vật lí; có $C_4^2$ cách trao cho Hùng và Hậu phần thưởng gồm $1$ quyển sách môn Toán và $1$ quyển sách môn Hóa học; có $C_5^2$ cách trao cho Hùng và Hậu phần thưởng gồm $1$ quyển sách môn Vật lí và $1$ quyển sách môn Hóa học. Vậy có $C_3^2 + C_4^2 + C_5^2 = 19$ cách trao thưởng sao cho Hùng và Hậu nhận được phần thưởng giống nhau.

**Lời giải của bạn Phúc:** Tương tự tính được $x = 3, y = 4, z = 5$. Ta xét $3$ trường hợp sau đây:
- Có $C_3^2$ cách trao cho Hùng và Hậu phần thưởng Toán – Vật lí, và $\dfrac{10!}{4! \cdot 5!}$ cách trao $10$ phần thưởng còn lại cho $10$ bạn còn lại.
- Có $C_4^2$ cách trao cho Hùng và Hậu phần thưởng Toán – Hóa học, và $\dfrac{10!}{3! \cdot 2! \cdot 5!}$ cách trao $10$ phần thưởng còn lại.
- Có $C_5^2$ cách trao cho Hùng và Hậu phần thưởng Vật lí – Hóa học, và $\dfrac{10!}{3! \cdot 4! \cdot 3!}$ cách trao $10$ phần thưởng còn lại.

Vậy có $C_3^2 \cdot \dfrac{10!}{4! \cdot 5!} + C_4^2 \cdot \dfrac{10!}{3! \cdot 2! \cdot 5!} + C_5^2 \cdot \dfrac{10!}{3! \cdot 4! \cdot 3!} = 60900$ cách trao thưởng sao cho Hùng và Hậu nhận được phần thưởng giống nhau.

*Theo bạn, lời giải của bạn nào đúng? Lời giải của bạn thế nào?*

*(Nguyễn Văn Xá — GV THPT Yên Phong số 2, Bắc Ninh)*
