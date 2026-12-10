---
layout: thtt_article
title: "Từ máy Turing đến máy Vi tính"
slug: "10-lich-su-toan-turing"
section: "Lịch sử toán học"
author: "Phạm Trà Ân (Viện Toán học)"
issue: 259
month: 1
year: 1999
magazine_pages: "21–22"
lang: vi
permalink: /thtt/259/10-lich-su-toan-turing/
---

Nói một cách ngắn gọn, Tin học là ngành khoa học về xử lí thông tin bằng máy tính điện tử. Trong Tin học, máy tính vừa là công cụ vừa là đối tượng nghiên cứu. Các nhà toán học sáng tạo ra các mô hình toán học của máy tính, nghiên cứu các khía cạnh toán học khác nhau trên mô hình này, từ đó rút ra máy tính có thể làm được gì và không làm được gì.

## Ôtômát hữu hạn và máy cộng nhị phân

Vì chỉ có bộ nhớ trong, nên cho dù có lớn đến mấy, bộ nhớ của máy cũng chỉ là hữu hạn. Ta xét một máy toán học gọi là **ôtômát hữu hạn** (trạng thái), kí hiệu là $A = (S, I, O, f, g, s_0)$, gồm:
- tập $S$ hữu hạn các trạng thái, với trạng thái ban đầu $s_0 \in S$;
- tập $I$ hữu hạn các tín hiệu vào, tập $O$ hữu hạn các tín hiệu ra;
- hàm chuyển trạng thái $f: S \times I \to S$ và hàm ra $g: S \times I \to O$.

Xét bài toán thiết kế máy $A$ thực hiện phép cộng $2$ số bất kì ở dạng nhị phân $(x)_2 = x_1x_2\ldots x_k$ và $(y)_2 = y_1y_2\ldots y_k$. Tín hiệu vào là các cặp $(x_i, y_i) \in I = \{00, 01, 10, 11\}$, tín hiệu ra là $O = \{0, 1\}$. Ta chỉ cần $2$ trạng thái: $s_0$ (không nhớ) và $s_1$ (có nhớ $1$ từ bước trước).

### Bảng 1. Dạng bảng của máy $A$

| Trạng thái | $f(s, 00)$ | $f(s, 01)$ | $f(s, 10)$ | $f(s, 11)$ | $g(s, 00)$ | $g(s, 01)$ | $g(s, 10)$ | $g(s, 11)$ |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| $s_0$ | $s_0$ | $s_0$ | $s_0$ | $s_1$ | $0$ | $1$ | $1$ | $0$ |
| $s_1$ | $s_0$ | $s_1$ | $s_1$ | $s_1$ | $1$ | $0$ | $0$ | $1$ |

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/259/figures/fig-turing-h2.svg' | relative_url }}" alt="Đồ thị ô-tô-mát hữu hạn máy cộng nhị phân A">
  <figcaption>Hình 2. Dạng đồ thị có hướng của máy cộng nhị phân $A$ (cạnh $a/b$ ứng với vào $a$, ra $b$)</figcaption>
</figure>

### Kiểm nghiệm phép cộng $(13)_2 + (5)_2 = (18)_2$ trên máy $A$

Trên giấy: $(1101)_2 + (0101)_2 = (10010)_2$. Trên máy $A$ (đọc từ phải sang trái, bắt đầu ở $s_0$):

| Bước | Bit cuối $\leftarrow$ | $\dots$ | $\dots$ | $\dots$ | Bit đầu |
| --- | :---: | :---: | :---: | :---: | :---: |
| **Vào $x$** | $1$ | $0$ | $1$ | $1$ | $0$ |
| **Vào $y$** | $1$ | $0$ | $1$ | $0$ | $0$ |
| **Trạng thái $s$** | $s_0 \to s_1$ | $s_1 \to s_0$ | $s_0 \to s_1$ | $s_1 \to s_1$ | $s_1 \to s_0$ |
| **Ra $z$** | $0$ | $1$ | $0$ | $0$ | $1$ |

## Từ ôtômát hữu hạn đến máy Turing

Như vậy mọi máy tính chỉ cần có bộ nhớ trong tối thiểu là $2$ trạng thái đều có thể thực hiện được phép cộng $2$ số bất kì ở dạng nhị phân.

Tình huống sẽ khác đi nếu ta xét **phép nhân $2$ số bất kì** ở dạng nhị phân. Về mặt trực quan, để nhân $2$ số ta cần đến thông tin về độ dài của số nhân và số bị nhân. Vì vậy dù bộ nhớ trong của máy có lớn đến mấy, cũng chỉ là hữu hạn, và chỉ cần xét phép nhân của $2$ số đủ lớn thì máy sẽ không còn đủ sức "nhớ" nữa — sẽ xuất hiện hiện tượng **"tràn bộ nhớ"** và rối loạn thông tin.

Do đó, để thực hiện phép nhân $2$ số bất kì ở dạng nhị phân, dùng máy chỉ có bộ nhớ trong là không đủ, mà phải dùng đến máy có thêm **bộ nhớ ngoài vô hạn tiềm năng** (tại mọi thời điểm dung lượng bộ nhớ ngoài là hữu hạn, nhưng cần đến bao nhiêu có bấy nhiêu). Đó chính là **máy Turing**, một mô hình toán học của máy tính hiện đại, đã được nhà toán học Turing đề xuất vào năm 1938, góp phần tạo ra "Cái thủa ban đầu" của Tin học.
