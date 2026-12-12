---
layout: thtt_article
title: "Bài toán tính tổng quen thuộc và ứng dụng"
slug: "02-bai-toan-tinh-tong-quen-thuoc-va-ung-dung"
section: "Dành cho Trung học cơ sở"
author: "Phan Đình Ánh (GV THCS Thạch Kim, Lộc Hà, Hà Tĩnh)"
issue: 454
month: "04"
year: 2015
magazine_pages: "1–2"
pages: "1–2"
lang: vi
permalink: /thtt/454/02-bai-toan-tinh-tong-quen-thuoc-va-ung-dung/
---

Sau đây chúng tôi xin minh họa một số bài toán tính tổng quen thuộc và ứng dụng của chúng.

**Bài toán 1.** Tính các tổng sau:

$$A = 1 \cdot 2 + 2 \cdot 3 + \dots + n(n + 1) \quad (n \in \mathbb{N}^*)$$

$$B = 1 \cdot 2 \cdot 3 + 2 \cdot 3 \cdot 4 + \dots + n(n + 1)(n + 2) \quad (n \in \mathbb{N}^*).$$

**Bài toán 2.** Tính các tổng sau:

$$C = 1^2 + 2^2 + 3^2 + \dots + n^2 \quad (n \in \mathbb{N}^*).$$

$$D = 1^3 + 2^3 + 3^3 + \dots + n^3 \quad (n \in \mathbb{N}^*).$$

Việc tính các tổng quen thuộc trên không khó đối với các bạn học toán. Ta có ngay kết quả:

$$A = 1 \cdot 2 + 2 \cdot 3 + \dots + n(n + 1) = \frac{n(n + 1)(n + 2)}{3} \quad (n \in \mathbb{N}^*) \tag{1}$$

$$B = 1 \cdot 2 \cdot 3 + 2 \cdot 3 \cdot 4 + \dots + n(n + 1)(n + 2) = \frac{n(n + 1)(n + 2)(n + 3)}{4} \quad (n \in \mathbb{N}^*) \tag{2}$$

*Nhận xét:* Các tổng ở bài toán 1 và bài toán 2 có mối liên hệ với nhau, cụ thể như sau:

$$A = 1 \cdot 2 + 2 \cdot 3 + \dots + n(n + 1) = \frac{n(n + 1)(n + 2)}{3}$$

$$\Leftrightarrow 1(1 + 1) + 2(2 + 1) + \dots + n(n + 1) = \frac{n(n + 1)(n + 2)}{3}$$

$$\Leftrightarrow (1^2 + 2^2 + \dots + n^2) + (1 + 2 + \dots + n) = \frac{n(n + 1)(n + 2)}{3}$$

$$\Leftrightarrow 1^2 + 2^2 + \dots + n^2 = \frac{n(n + 1)(n + 2)}{3} - \frac{n(n + 1)}{2} = \frac{n(n + 1)(2n + 1)}{6}.$$

Vậy

$$C = 1^2 + 2^2 + \dots + n^2 = \frac{n(n + 1)(2n + 1)}{6} \quad (n \in \mathbb{N}^*) \tag{3}$$

Tương tự:

$$B = 1 \cdot 2 \cdot 3 + 2 \cdot 3 \cdot 4 + \dots + n(n + 1)(n + 2) = \frac{n(n + 1)(n + 2)(n + 3)}{4}$$

$$\Leftrightarrow (2 - 1)2(2 + 1) + (3 - 1)3(3 + 1) + \dots + (n + 1 - 1)(n + 1)(n + 1 + 1) = \frac{n(n + 1)(n + 2)(n + 3)}{4}$$

$$\Leftrightarrow 2(2^2 - 1) + 3(3^2 - 1) + \dots + (n + 1)[(n + 1)^2 - 1] = \frac{n(n + 1)(n + 2)(n + 3)}{4}$$

$$\Leftrightarrow (2^3 + 3^3 + \dots + (n + 1)^3) - (2 + 3 + \dots + n + 1) = \frac{n(n + 1)(n + 2)(n + 3)}{4}$$

$$\Leftrightarrow (1^3 + 2^3 + \dots + (n + 1)^3) - (1 + 2 + \dots + n + 1) = \frac{n(n + 1)(n + 2)(n + 3)}{4}$$

$$\Leftrightarrow 1^3 + 2^3 + \dots + (n + 1)^3 = \frac{n(n + 1)(n + 2)(n + 3)}{4} + \frac{(n + 1)(n + 2)}{2} = \left[\frac{(n + 1)(n + 2)}{2}\right]^2.$$

*(Bản in rút gọn chỉ số về $n$ ở dòng cuối).* Vậy:

$$D = 1^3 + 2^3 + 3^3 + \dots + n^3 = \left[\frac{n(n + 1)}{2}\right]^2 = (1 + 2 + \dots + n)^2 \quad (n \in \mathbb{N}^*) \tag{4}$$

Sau đây là một vài ứng dụng của các kết quả trên:

**Bài 1.** Cho $S = 1 \cdot 2 \cdot 3 + 2 \cdot 3 \cdot 4 + \dots + n(n + 1)(n + 2)$ ($n \in \mathbb{N}^*$). Chứng minh rằng $\sqrt{4S + 1}$ là số tự nhiên.

*Lời giải.* Theo kết quả (2), ta có:

$$4S + 1 = n(n + 1)(n + 2)(n + 3) + 1 = (n^2 + 3n)(n^2 + 3n + 2) + 1 = (n^2 + 3n + 1)^2$$

$$\Rightarrow \sqrt{4S + 1} = n^2 + 3n + 1 \in \mathbb{N}^*.$$

Vậy $\sqrt{4S + 1}$ là số tự nhiên với $n \in \mathbb{N}^*$.

**Bài 2.** Tìm số tự nhiên $n$ biết rằng:

$$\frac{1}{\sqrt{1^3 + 2^3}} + \frac{1}{\sqrt{1^3 + 2^3 + 3^3}} + \dots + \frac{1}{\sqrt{1^3 + 2^3 + 3^3 + \dots + n^3}} = \frac{2013}{2015}.$$

*Lời giải.* Theo kết quả (4), ta có:

$$\frac{1}{1 + 2} + \frac{1}{1 + 2 + 3} + \dots + \frac{1}{1 + 2 + 3 + \dots + n} = \frac{2013}{2015}$$

$$\Leftrightarrow \frac{2}{2 \cdot 3} + \frac{2}{3 \cdot 4} + \dots + \frac{2}{n(n + 1)} = \frac{2013}{2015} \Leftrightarrow 1 - \frac{2}{3} + \frac{2}{3} - \frac{2}{4} + \dots + \frac{2}{n} - \frac{2}{n + 1} = \frac{2013}{2015}$$

$$\Leftrightarrow \frac{n - 1}{n + 1} = \frac{2013}{2015} \Leftrightarrow n = 2014.$$

**Bài 3.** Một bàn cờ vua Quốc tế có $8 \times 8 = 64$ ô vuông đơn vị. Hỏi bàn cờ vua đó có tất cả mấy hình vuông?

*Lời giải (h.1).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/454/figures/fig-02-h1.svg' | relative_url }}" alt="Hình 1 — Bàn cờ vua 8×8">
  <figcaption>Hình 1</figcaption>
</figure>

- Số hình vuông có cạnh bằng $8$ là: $1 = 1^2$.
- Số hình vuông có cạnh bằng $7$ là: $4 = 2^2$.
- Số hình vuông có cạnh bằng $6$ là: $9 = 3^2$.
- ...
- Số hình vuông có cạnh bằng $2$ là: $49 = 7^2$.
- Số hình vuông có cạnh bằng $1$ là: $64 = 8^2$.

Vậy có tất cả:

$$1^2 + 2^2 + 3^2 + \dots + 7^2 + 8^2 \stackrel{\text{theo (3)}}{=} \frac{8(8 + 1)(2 \cdot 8 + 1)}{6} = 204 \text{ (hình vuông)}.$$

**Bài 4.** Một nền nhà hình chữ nhật có kích thước $8 \times 9$ ô vuông đơn vị (gồm các viên gạch lát hình vuông bằng nhau). Hỏi nền nhà đó có bao nhiêu hình vuông?

*Lời giải.*
- Số hình vuông có cạnh bằng $8$ là: $1 \cdot 2$.
- Số hình vuông có cạnh bằng $7$ là: $2 \cdot 3$.
- Số hình vuông có cạnh bằng $6$ là: $3 \cdot 4$.
- ...
- Số hình vuông có cạnh bằng $2$ là: $7 \cdot 8$.
- Số hình vuông có cạnh bằng $1$ là: $8 \cdot 9$.

Vậy lưới ô vuông đó có tất cả:

$$1 \cdot 2 + 2 \cdot 3 + \dots + 7 \cdot 8 + 8 \cdot 9 \stackrel{\text{theo (1)}}{=} \frac{8 \cdot 9 \cdot 10}{3} = 240 \text{ (hình vuông)}.$$

**Bài 5.** Một khối lập phương có thể tích $8 \times 8 \times 8 = 512$ hình lập phương đơn vị bằng nhau xếp khít nhau. Hỏi khối lập phương đó có bao nhiêu hình lập phương?

*Lời giải (h.2).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/454/figures/fig-02-h2.svg' | relative_url }}" alt="Hình 2 — Khối lập phương 8×8×8">
  <figcaption>Hình 2</figcaption>
</figure>

- Số hình lập phương có cạnh bằng $8$ là: $1 = 1^3$.
- Số hình lập phương có cạnh bằng $7$ là: $8 = 2^3$.
- Số hình lập phương có cạnh bằng $6$ là: $27 = 3^3$.
- ...
- Số hình lập phương có cạnh bằng $2$ là: $343 = 7^3$.
- Số hình lập phương có cạnh bằng $1$ là: $512 = 8^3$.

Vậy khối lập phương đó có:

$$1^3 + 2^3 + 3^3 + \dots + 8^3 \stackrel{\text{theo (4)}}{=} \left[\frac{8 \cdot 9}{2}\right]^2 = 1296 \text{ (hình lập phương)}.$$

## Bài tập

Để luyện tập, các em có thể làm các bài tập sau:

1. Một mảnh lưới hình chữ nhật có kích thước là $8 \times 10 = 80$ ô vuông đơn vị bằng nhau. Hỏi mảnh lưới đó có bao nhiêu hình vuông?
2. Một khối hộp chữ nhật có thể tích là $8 \times 9 \times 10 = 720$ hình lập phương đơn vị bằng nhau xếp khít nhau. Hỏi khối hộp chữ nhật đó có bao nhiêu hình lập phương?
