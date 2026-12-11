---
layout: thtt_article
title: "Sử dụng chiều biến thiên của hàm số tìm điều kiện về số nghiệm của phương trình"
slug: "04-su-dung-chieu-bien-thien-cua-ham-so-tim-dieu-kien-ve-so-nghiem"
section: "Chuẩn bị thi vào Đại học"
author: "Thịnh Thị Bạch Tuyết (GV trường Dự bị Đại học Dân tộc, Sầm Sơn, Thanh Hóa)"
issue: 376
month: "10"
year: 2008
magazine_pages: "6–7, 15"
pages: "6–7, 15"
lang: vi
permalink: /thtt/376/04-su-dung-chieu-bien-thien-cua-ham-so-tim-dieu-kien-ve-so-nghiem/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/376/photos/muc-dai-hoc.webp' | relative_url }}" alt="Chuyên mục Chuẩn bị cho kì thi tốt nghiệp THPT và thi vào Đại học">
</figure>

Khảo sát sự biến thiên của hàm số trên tập xác định của nó giúp ta giải quyết được nhiều bài toán về phương trình, bất phương trình, hệ phương trình và hệ bất phương trình. Trong bài viết này, chúng ta sẽ sử dụng phương pháp khảo sát sự biến thiên của hàm số để giải quyết lớp bài tập tìm điều kiện về số nghiệm của phương trình thường gặp trong các kì thi tuyển sinh vào đại học, cao đẳng.

## Dạng toán: Tìm $m$ để phương trình $f(x) = m$ có đúng $n$ nghiệm thực

**Cách giải:**
- Khảo sát và lập bảng biến thiên của hàm số $y = f(x)$ trên tập xác định của nó.
- Căn cứ vào bảng biến thiên, xác định dáng điệu đồ thị hàm số $y = f(x)$ để suy ra các giá trị của $m$ cần tìm.

---

**Thí dụ 1.** *Tìm $m$ để phương trình sau có đúng hai nghiệm thực phân biệt:*

$$\sqrt{1 + x} + \sqrt{8 - x} + \sqrt{(1 + x)(8 - x)} = m.$$

**Lời giải.** Điều kiện $-1 \le x \le 8$. Xét hàm số $f(x) = \sqrt{1 + x} + \sqrt{8 - x} + \sqrt{(1 + x)(8 - x)}$ trên $[-1; 8]$. Ta có

$$f'(x) = \frac{1}{2\sqrt{1 + x}} - \frac{1}{2\sqrt{8 - x}} + \frac{7 - 2x}{2\sqrt{(1 + x)(8 - x)}}$$

$$= (7 - 2x)\left(\frac{1}{2\sqrt{1 + x}\sqrt{8 - x}(\sqrt{1 + x} + \sqrt{8 - x})} + \frac{1}{2\sqrt{(1 + x)(8 - x)}}\right).$$

Vì biểu thức trong ngoặc luôn dương với mọi $x \in (-1; 8)$ nên dấu của $f'(x)$ chỉ phụ thuộc vào dấu của nhị thức $7 - 2x$. Ta có bảng biến thiên:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/376/figures/04-bbt-1.svg' | relative_url }}" alt="Bảng biến thiên Thí dụ 1">
  <figcaption>Bảng biến thiên Thí dụ 1</figcaption>
</figure>

Từ bảng biến thiên suy ra các giá trị của $m$ cần tìm là $3 \le m < \dfrac{9}{2} + 3\sqrt{2}$.

---

**Thí dụ 2** *(Đề thi TSĐH khối A năm 2008)*. *Tìm $m$ để phương trình sau có đúng hai nghiệm thực phân biệt:*

$$\sqrt[4]{2x} + \sqrt{2x} + 2\sqrt[4]{6 - x} + 2\sqrt{6 - x} = m.$$

**Lời giải.** Điều kiện $0 \le x \le 6$. Xét hàm số $f(x) = \sqrt[4]{2x} + \sqrt{2x} + 2\sqrt[4]{6 - x} + 2\sqrt{6 - x}$ trên $[0; 6]$. Ta có

$$f'(x) = \frac{1}{2}\left(\frac{1}{\sqrt[4]{(2x)^3}} - \frac{1}{\sqrt[4]{(6 - x)^3}}\right) + \left(\frac{1}{\sqrt{2x}} - \frac{1}{\sqrt{6 - x}}\right).$$

Đặt $u(x) = \dfrac{1}{\sqrt[4]{(2x)^3}} - \dfrac{1}{\sqrt[4]{(6 - x)^3}}$ và $v(x) = \dfrac{1}{\sqrt{2x}} - \dfrac{1}{\sqrt{6 - x}}$, ta thấy $u(2) = v(2) = 0$ nên $f'(2) = 0$. Hơn nữa $u(x), v(x)$ cùng dương trên $(0; 2)$ và cùng âm trên $(2; 6)$. Ta có bảng biến thiên:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/376/figures/04-bbt-2.svg' | relative_url }}" alt="Bảng biến thiên Thí dụ 2">
  <figcaption>Bảng biến thiên Thí dụ 2</figcaption>
</figure>

Từ bảng biến thiên suy ra các giá trị của $m$ cần tìm là $2\sqrt{6} + 2\sqrt[4]{6} \le m < 3\sqrt{2} + 6$.

---

**Thí dụ 3.** *Tìm $m$ để phương trình $\tan^2 x + \cot^2 x + m(\tan x + \cot x) + 3 = 0$ có nghiệm.*

**Lời giải.** Điều kiện $\sin x \ne 0$ và $\cos x \ne 0 \Leftrightarrow x \ne \dfrac{k\pi}{2}$ ($k \in \mathbb{Z}$). Đặt $t = \tan x + \cot x$, khi đó $|t| \ge 2$. Phương trình trở thành $t^2 + mt + 1 = 0$.

Nhận thấy $t = 0$ không phải là nghiệm, do đó $m = -\dfrac{t^2 + 1}{t} = -t - \dfrac{1}{t}$. Xét hàm $y = -t - \dfrac{1}{t}$ với $|t| \ge 2$. Ta có $y' = -1 + \dfrac{1}{t^2}$; $y' = 0 \Leftrightarrow t = \pm 1$. Bảng biến thiên:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/376/figures/04-bbt-3.svg' | relative_url }}" alt="Bảng biến thiên Thí dụ 3">
  <figcaption>Bảng biến thiên Thí dụ 3</figcaption>
</figure>

Từ bảng biến thiên ta thấy phương trình đã cho có nghiệm khi $m \ge \dfrac{5}{2}$ hoặc $m \le -\dfrac{5}{2}$.

## Bài tập tự luyện
1. Tìm $m$ để phương trình $mx - \sqrt{x - 3} = m + 1$ có nghiệm.
2. Tìm $m$ để phương trình $x + m = m\sqrt{x^2 + 1}$ có đúng hai nghiệm thực phân biệt.
3. Tìm $m$ để phương trình $x\sqrt{x} + \sqrt{x + 12} = m(\sqrt{5 - x} + \sqrt{4 - x})$ có nghiệm.
4. Tìm $m$ để phương trình $2x + \sqrt{x} + \sqrt{x + 7} + 2\sqrt{x^2 + 7x} = m$ có nghiệm.
5. Tìm $m$ để phương trình $\sin x + 2\cos\dfrac{x}{2} = m\left(\cos x + 2\sin\dfrac{x}{2}\right)$ có nghiệm trong đoạn $\left[0; \dfrac{\pi}{2}\right]$.
