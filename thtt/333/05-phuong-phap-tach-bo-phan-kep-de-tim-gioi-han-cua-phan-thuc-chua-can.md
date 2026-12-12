---
layout: thtt_article
title: "Phương pháp tách bộ phận kép để tìm giới hạn của phân thức chứa căn"
slug: "05-phuong-phap-tach-bo-phan-kep-de-tim-gioi-han-cua-phan-thuc-chua-can"
section: "Phương pháp giải toán"
author: "Phạm Quốc Phong"
issue: 333
month: "03"
year: 2005
magazine_pages: "6–7"
pages: "6–7"
lang: vi
permalink: /thtt/333/05-phuong-phap-tach-bo-phan-kep-de-tim-gioi-han-cua-phan-thuc-chua-can/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/333/photos/banner-ppgt.webp' | relative_url }}" alt="Chuyên mục Phương pháp giải toán">
</figure>

*Phạm Quốc Phong (GV THPT Hồng Lĩnh, Hà Tĩnh)*

Trong bài *Phương pháp gọi số hạng vắng* trên tạp chí THTT số 262, tháng 4 năm 1999 đã nêu hai thuật toán để tìm giới hạn dạng $\frac{0}{0}$ của một số hàm số chứa căn thức. Nay chúng tôi xin trình bày thêm *Phương pháp tách bộ phận kép*, đó là thuật toán thứ ba để xác định biểu thức chứa ẩn vắng mặt trong khi tìm giới hạn của phân thức chứa căn.

### Nội dung phương pháp

Muốn tìm giới hạn

$$T = \lim_{x \to a} \frac{\sqrt[m]{f(x)} - \sqrt[n]{g(x)}}{(x-a)^k} \qquad (*)$$

có dạng $\frac{0}{0}$ ($n, m, k$ là các số tự nhiên, $1 \le k \le \min\{m, n\}$) ta biến đổi bằng cách thêm bớt biểu thức $\frac{h(x)}{(x-a)^k}$ vào phân thức phải tìm giới hạn:

$$\frac{\sqrt[m]{f(x)} - \sqrt[n]{g(x)}}{(x-a)^k} = \frac{\sqrt[m]{f_1(x) + [h(x)]^m} - h(x)}{(x-a)^k} + \frac{h(x) - \sqrt[n]{g_1(x) + [h(x)]^n}}{(x-a)^k}$$

$$= \frac{f_1(x)}{(x-a)^k \cdot Q_f(x)} + \frac{-g_1(x)}{(x-a)^k \cdot Q_g(x)}$$

trong đó $Q_f(x), Q_g(x)$ theo thứ tự là biểu thức liên hợp của $\sqrt[m]{f(x)} - h(x)$ và $h(x) - \sqrt[n]{g(x)}$. Lúc đó

$$T = \lim_{x \to a}\frac{f_1(x)}{(x-a)^k \cdot Q_f(x)} + \lim_{x \to a}\frac{-g_1(x)}{(x-a)^k \cdot Q_g(x)}.$$

Điều quan trọng là chọn được $h(x)$ sao cho các giới hạn $\lim_{x \to a}\frac{f_1(x)}{(x-a)^k \cdot Q_f(x)}$, $\lim_{x \to a}\frac{-g_1(x)}{(x-a)^k \cdot Q_g(x)}$ có dạng xác định hoặc dạng quen thuộc.

Dưới đây là các thí dụ minh họa.

### Thí dụ 1. Tìm giới hạn

$$T = \lim_{x \to 0}\frac{\sqrt{8x^3 + x^2 + 6x + 9} - \sqrt[3]{9x^2 + 27x + 27}}{x^3}.$$

**Lời giải.** Đặt $f(x) = 8x^3 + x^2 + 6x + 9 = 8x^3 + (x+3)^2$, $g(x) = 9x^2 + 27x + 27 = -x^3 + (x+3)^3$, ở đây $h(x) = x + 3$.

Viết lại:

$$T = \lim_{x \to 0}\left(\frac{\sqrt{f(x)} - (x+3)}{x^3} + \frac{(x+3) - \sqrt[3]{g(x)}}{x^3}\right) \qquad (1).$$

Ta có:

$$T_1 = \lim_{x \to 0}\frac{\sqrt{f(x)} - (x+3)}{x^3} = \lim_{x \to 0}\frac{f(x) - (x+3)^2}{x^3(\sqrt{f(x)} + x + 3)} = \lim_{x \to 0}\frac{8x^3}{x^3(\sqrt{f(x)} + x + 3)} = \lim_{x \to 0}\frac{8}{\sqrt{f(x)} + x + 3} = \frac{4}{3} \qquad (2).$$

$$T_2 = \lim_{x \to 0}\frac{(x+3) - \sqrt[3]{g(x)}}{x^3} = \lim_{x \to 0}\frac{(x+3)^3 - g(x)}{x^3\left[(x+3)^2 + (x+3)\sqrt[3]{g(x)} + \sqrt[3]{(g(x))^2}\right]} = \lim_{x \to 0}\frac{1}{(x+3)^2 + (x+3)\sqrt[3]{g(x)} + \sqrt[3]{(g(x))^2}} = \frac{1}{27} \qquad (3).$$

Từ (1), (2), (3) ta có $T = \frac{4}{3} + \frac{1}{27} = \frac{37}{27}$.

**Lưu ý.**
- Biểu thức $h(x)$ được xác định từ các biểu thức $f(x), g(x)$ và được gọi là *bộ phận kép* trong bài toán tìm giới hạn dạng $(*)$.
- Một vài số hạng của bộ phận kép $h(x)$ có thể bị ẩn trong $f_1(x), g_1(x)$, ta phải tìm chúng để xác định chính xác biểu thức $h(x)$.

### Thí dụ 2. Tìm giới hạn

$$T = \lim_{x \to 0}\frac{\sqrt{\dfrac{\cos 2x + \sqrt[3]{1+3x}}{2}} - \sqrt[3]{\dfrac{\cos 3x + 3\cos x - \ln(1+x)^4}{4}}}{x}.$$

**Lời giải.** Đặt

$$f(x) = \frac{\cos 2x + \sqrt[3]{1+3x}}{2} = \cos^2 x + \frac{\sqrt[3]{1+3x} - 1}{2};$$

$$g(x) = \frac{\cos 3x + 3\cos x - \ln(1+x)^4}{4} = \cos^3 x - \ln(1+x);$$

ở đây $h(x) = \cos x$.

Viết lại:

$$T = \lim_{x \to 0}\frac{\sqrt{f(x)} - \sqrt[3]{g(x)}}{x} = \lim_{x \to 0}\left(\frac{\sqrt{f(x)} - \cos x}{x} + \frac{\cos x - \sqrt[3]{g(x)}}{x}\right) \qquad (4).$$

Ta có:

$$T_1 = \lim_{x \to 0}\frac{\sqrt{f(x)} - \cos x}{x} = \lim_{x \to 0}\frac{f(x) - \cos^2 x}{x(\sqrt{f(x)} + \cos x)} = \lim_{x \to 0}\frac{\sqrt[3]{1+3x} - 1}{2x(\sqrt{f(x)} + \cos x)} = \lim_{x \to 0}\left(\frac{\sqrt[3]{1+3x} - 1}{x} \cdot \frac{1}{2(\sqrt{f(x)} + \cos x)}\right) = \frac{1}{4} \qquad (5).$$

$$T_2 = \lim_{x \to 0}\frac{\cos x - \sqrt[3]{g(x)}}{x} = \lim_{x \to 0}\frac{\cos^3 x - g(x)}{x\left(\cos^2 x + \cos x\sqrt[3]{g(x)} + \sqrt[3]{g^2(x)}\right)}$$

$$= \lim_{x \to 0}\frac{\ln(1+x)}{x\left(\cos^2 x + \cos x\sqrt[3]{g(x)} + \sqrt[3]{g^2(x)}\right)} = \lim_{x \to 0}\left(\frac{\ln(1+x)}{x} \cdot \frac{1}{\cos^2 x + \cos x\sqrt[3]{g(x)} + \sqrt[3]{g^2(x)}}\right) = \frac{1}{3} \qquad (6).$$

Từ (4), (5), (6) có $T = \frac{1}{4} + \frac{1}{3} = \frac{7}{12}$.

### Thí dụ 3. Tìm giới hạn

$$T = \lim_{x \to 0}\frac{\sqrt{\cos 2x - 2x} - \sqrt[4]{\sqrt{1+2x^2} - 4x}}{x^2}.$$

**Lời giải.** Đặt

$$f(x) = \cos 2x - 2x = (1-x)^2 - x^2 - 2\sin^2 x \quad \text{hay} \quad f(x) - (1-x)^2 = -x^2 - 2\sin^2 x,$$

$$g(x) = \sqrt{1+2x^2} - 4x = (1-x)^4 - x^4 + 4x^3 - 6x^2 - 1 + \sqrt{1+2x^2}$$

hay $(1-x)^4 - g(x) = (x^4 - 4x^3 + 6x^2 + 1) - \sqrt{1+2x^2}$, ở đây $h(x) = 1 - x$.

Viết lại:

$$T = \lim_{x \to 0}\frac{\sqrt{f(x)} - (1-x)}{x^2} + \lim_{x \to 0}\frac{(1-x) - \sqrt[4]{g(x)}}{x^2} \qquad (7).$$

Ta có:

$$T_1 = \lim_{x \to 0}\frac{\sqrt{f(x)} - (1-x)}{x^2} = \lim_{x \to 0}\frac{f(x) - (1-x)^2}{x^2(\sqrt{f(x)} + 1 - x)} = \lim_{x \to 0}\frac{-x^2 - 2\sin^2 x}{x^2(\sqrt{f(x)} + 1 - x)} = \lim_{x \to 0}\frac{-1 - 2\left(\dfrac{\sin x}{x}\right)^2}{\sqrt{f(x)} + (1-x)} = -\frac{3}{2} \qquad (8).$$

$$T_2 = \lim_{x \to 0}\frac{(1-x) - \sqrt[4]{g(x)}}{x^2} = \lim_{x \to 0}\frac{(1-x)^4 - g(x)}{x^2\left[(1-x)^3 + (1-x)^2\sqrt[4]{g(x)} + (1-x)\sqrt[4]{g^2(x)} + \sqrt[4]{g^3(x)}\right]}$$

$$= \lim_{x \to 0}\frac{x^2 - 4x + 6 - \dfrac{\sqrt{1+2x^2} - 1}{x^2}}{(1-x)^3 + (1-x)^2\sqrt[4]{g(x)} + (1-x)\sqrt[4]{g^2(x)} + \sqrt[4]{g^3(x)}} = \frac{5}{4} \qquad (9).$$

Từ (7), (8), (9) có $T = -\frac{3}{2} + \frac{5}{4} = -\frac{1}{4}$.

### Bài tập tự luyện

Mời các bạn thử sử dụng phương pháp tách bộ phận kép đã nêu để tìm các giới hạn sau:

1. $\lim_{x \to 0}\dfrac{\sqrt{1+2x} - \sqrt[3]{1+3x}}{x^2}$ *(Đề thi TS vào Trường Đại học Thủy Lợi Hà Nội, 2001)*.
2. $\lim_{x \to 0}\dfrac{\sqrt{3 + 2x + x^2 - 2\cos 2x} - \sqrt[4]{2 + 4x + x^3 - \sqrt{1+2x^2}}}{x^2}$.
3. $\lim_{x \to 0}\dfrac{\sqrt{1+52x} + x\ln(1+x) - \sqrt[3]{1+3x}}{3x^2}$.
4. $\lim_{x \to 0}\dfrac{x^3}{\sqrt{(1+2x)(1+x^2)} - \sqrt[3]{(1+3x)(1+3x^2)}}$.
