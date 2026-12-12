---
layout: thtt_article
title: "Kỹ thuật sử dụng điểm rơi khi dùng bất đẳng thức Cauchy"
slug: 01-ky-thuat-su-dung-diem-roi-khi-dung-bat-dang-thuc-cauchy
section: "Dành cho Trung học Cơ sở"
author: "Nguyễn Ngọc Hân (Tạp chí Toán Tuổi thơ)"
issue: 476
month: "02"
year: 2017
magazine_pages: "1–3"
pages: "1–3"
lang: vi
permalink: /thtt/476/01-ky-thuat-su-dung-diem-roi-khi-dung-bat-dang-thuc-cauchy/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/476/photos/header-thcs.webp' | relative_url }}" alt="Dành cho Trung học cơ sở">
</figure>

Khi chứng minh bất đẳng thức (BĐT), việc dự đoán chính xác vị trí xảy ra dấu bằng (điểm rơi) giúp chọn các số hạng áp dụng BĐT Cauchy hợp lí nhất. Bài viết này xét các bài toán chứng minh BĐT bằng BĐT Cauchy có dấu bằng xảy ra khi các biến $x, y, z$ bằng nhau.

## Bài toán 1

Cho $x, y, z > 0$ thỏa mãn $x + y + z = 1$. Chứng minh rằng

$$A = x^4 + y^4 + z^4 \ge \frac{1}{27}.$$

**Phân tích.** Điểm rơi là $x = y = z = \frac{1}{3}$. Để hạ bậc từ $x^4$ xuống bậc nhất $x$ (nhằm tận dụng giả thiết $x + y + z = 1$) mà vẫn giữ nguyên điểm rơi tại $x = \frac{1}{3}$, ta áp dụng BĐT Cauchy cho bốn số gồm $x^4$ và ba số $\left(\frac{1}{3}\right)^4$.

**Lời giải.** Áp dụng BĐT Cauchy ta có:

$$x^4 + \left(\frac{1}{3}\right)^4 + \left(\frac{1}{3}\right)^4 + \left(\frac{1}{3}\right)^4 \ge 4\sqrt[4]{x^4\left(\frac{1}{3}\right)^{12}} = \frac{4}{27}x. \tag{1}$$

Tương tự:

$$y^4 + \left(\frac{1}{3}\right)^4 + \left(\frac{1}{3}\right)^4 + \left(\frac{1}{3}\right)^4 \ge \frac{4}{27}y, \tag{2}$$

$$z^4 + \left(\frac{1}{3}\right)^4 + \left(\frac{1}{3}\right)^4 + \left(\frac{1}{3}\right)^4 \ge \frac{4}{27}z. \tag{3}$$

Cộng vế theo vế (1), (2), (3):

$$x^4 + y^4 + z^4 + \frac{9}{81} \cdot 3 \quad \text{tức là}\quad x^4 + y^4 + z^4 + \frac{3}{27} \ge \frac{4}{27}(x + y + z) = \frac{4}{27}$$

$$\Rightarrow x^4 + y^4 + z^4 \ge \frac{1}{27}.$$

Dấu bằng xảy ra khi $x = y = z = \frac{1}{3}$.

## Bài toán 2

Cho $x, y, z > 0$ thỏa mãn $x + y + z = 1$. Chứng minh rằng

$$B = x^3 + y^3 + z^3 \ge \frac{1}{9}.$$

**Phân tích.** Điểm rơi là $x = y = z = \frac{1}{3}$. Áp dụng BĐT Cauchy cho ba số $x^3, \left(\frac{1}{3}\right)^3, \left(\frac{1}{3}\right)^3$.

**Lời giải.** Áp dụng BĐT Cauchy:

$$x^3 + \left(\frac{1}{3}\right)^3 + \left(\frac{1}{3}\right)^3 \ge 3\sqrt[3]{x^3\left(\frac{1}{3}\right)^6} = \frac{1}{3}x.$$

Thiết lập hai BĐT tương tự cho $y, z$ rồi cộng theo vế:

$$x^3 + y^3 + z^3 + \frac{2}{9} \ge \frac{1}{3}(x + y + z) = \frac{1}{3} \Rightarrow x^3 + y^3 + z^3 \ge \frac{1}{9}.$$

Dấu bằng xảy ra khi $x = y = z = \frac{1}{3}$.

## Bài toán 3

Cho $x, y, z > 0$ thỏa mãn $x + y + z = 1$. Chứng minh rằng

$$\sqrt{x(1 - x)} + \sqrt{y(1 - y)} + \sqrt{z(1 - z)} \le \sqrt{2}.$$

**Lời giải sai.** Áp dụng BĐT Cauchy: $\sqrt{x(1 - x)} \le \frac{x + 1 - x}{2} = \frac{1}{2}$. Cộng ba BĐT tương tự được $\sqrt{x(1 - x)} + \sqrt{y(1 - y)} + \sqrt{z(1 - z)} \le \frac{3}{2} \le \sqrt{2}$ (sai vì $\frac{3}{2} = 1{,}5 > \sqrt{2}$). Nguyên nhân sai là chọn điểm rơi $x = y = z = \frac{1}{2}$, không khớp với điểm rơi $x = y = z = \frac{1}{3}$.

**Lời giải đúng.** Tại $x = \frac{1}{3}$ thì $2x = 1 - x = \frac{2}{3}$. Do đó:

$$\sqrt{x(1 - x)} = \frac{\sqrt{2x(1 - x)}}{\sqrt{2}} \le \frac{2x + 1 - x}{2\sqrt{2}} = \frac{x + 1}{2\sqrt{2}}.$$

Tương tự cho $y, z$ rồi cộng theo vế:

$$\sqrt{x(1 - x)} + \sqrt{y(1 - y)} + \sqrt{z(1 - z)} \le \frac{x + y + z + 3}{2\sqrt{2}} = \frac{4}{2\sqrt{2}} = \sqrt{2}.$$

Dấu bằng xảy ra khi $x = y = z = \frac{1}{3}$.

## Bài toán 4

Cho $x, y, z > 0$ thỏa mãn $x + y + z = 1$. Chứng minh rằng

$$D = \sqrt[7]{x^3y^2z} + \sqrt[7]{y^3z^2x} + \sqrt[7]{z^3x^2y} \le \sqrt[7]{3}.$$

**Phân tích.** Điểm rơi là $x = y = z = \frac{1}{3}$. Tích $x^3y^2z = x\cdot x\cdot x\cdot y\cdot y\cdot z$ có $6$ thừa số, nên nhân và chia thêm $\frac{1}{3}$ trong căn bậc $7$ để áp dụng BĐT Cauchy cho $7$ số, đưa về bậc nhất theo $x, y, z$.

**Lời giải.** Áp dụng BĐT Cauchy:

$$\sqrt[7]{x^3y^2z} = \sqrt[7]{3}\cdot\sqrt[7]{x^3y^2z\cdot\frac{1}{3}} \le \sqrt[7]{3}\cdot\frac{3x + 2y + z + \frac{1}{3}}{7}.$$

Tương tự cho hai căn thức còn lại rồi cộng vế theo vế:

$$\sqrt[7]{x^3y^2z} + \sqrt[7]{y^3z^2x} + \sqrt[7]{z^3x^2y} \le \sqrt[7]{3}\cdot\frac{6(x + y + z) + 1}{7} = \sqrt[7]{3}.$$

Dấu bằng xảy ra khi $x = y = z = \frac{1}{3}$.

## Bài toán 5

Cho $x, y, z > 0$ thỏa mãn $x + y + z = 1$. Chứng minh rằng

$$27x^3\sqrt{x} + 27y^3\sqrt{y} + 27z^3\sqrt{z} + \sqrt{x} + \sqrt{y} + \sqrt{z} \ge 2\sqrt{3}.$$

**Lời giải.** Áp dụng BĐT Cauchy cho hai số:

$$27x^3\sqrt{x} + \sqrt{x} \ge 2\sqrt{27x^4} = 6\sqrt{3}\,x^2.$$

Tương tự cho $y, z$ rồi cộng theo vế:

$$27x^3\sqrt{x} + 27y^3\sqrt{y} + 27z^3\sqrt{z} + \sqrt{x} + \sqrt{y} + \sqrt{z} \ge 6\sqrt{3}(x^2 + y^2 + z^2). \tag{1}$$

Lại có $\left(x - \frac{1}{3}\right)^2 + \left(y - \frac{1}{3}\right)^2 + \left(z - \frac{1}{3}\right)^2 \ge 0$ suy ra

$$x^2 + y^2 + z^2 \ge \frac{2(x + y + z)}{3} - \frac{1}{3} = \frac{1}{3} \Rightarrow 6\sqrt{3}(x^2 + y^2 + z^2) \ge 2\sqrt{3}. \tag{2}$$

Từ (1) và (2) suy ra điều phải chứng minh. Dấu bằng xảy ra khi $x = y = z = \frac{1}{3}$.

## Bài toán 6

Cho $x, y, z > 0$ thỏa mãn $x + y + z = 2$. Chứng minh rằng

$$\sqrt[2017]{\frac{1}{x}} + \sqrt[2017]{\frac{1}{y}} + \sqrt[2017]{\frac{1}{z}} \ge 3\sqrt[2017]{\frac{3}{2}}.$$

**Lời giải.** Áp dụng BĐT Cauchy:

$$\sqrt[2017]{\frac{1}{x}} + \sqrt[2017]{\frac{1}{y}} + \sqrt[2017]{\frac{1}{z}} \ge 3\sqrt[2017\cdot 3]{\frac{1}{xyz}} \ge 3\sqrt[2017\cdot 3]{\frac{27}{(x + y + z)^3}} = 3\sqrt[2017]{\frac{3}{2}}.$$

Dấu bằng xảy ra khi $x = y = z = \frac{2}{3}$.

## Bài tập luyện tập

Cho $x, y, z > 0$ thỏa mãn $x + y + z = 1$. Chứng minh rằng:

1. $x\sqrt{x} + y\sqrt{y} + z\sqrt{z} \ge \dfrac{1}{\sqrt{3}}$.
2. $x^3 + y^3 + z^3 + x^2 + y^2 + z^2 \ge \dfrac{4}{9}$.
3. $(x^3 + y^3 + z^3)(x^4 + y^4 + z^4) \ge \dfrac{1}{243}$.
4. $xyz(1 - x)(1 - y)(1 - z) \le \dfrac{8}{27^2}$.
5. $\dfrac{1}{x} + \dfrac{1}{y} + \dfrac{1}{z} \ge 9$.
6. $\dfrac{1}{xyz} \ge 27$.
7. $\sqrt[n]{\dfrac{1}{x}} + \sqrt[n]{\dfrac{1}{y}} + \sqrt[n]{\dfrac{1}{z}} \ge 3\sqrt[n]{3}$ ($n \in \mathbb{N}^*$).
8. $3x\sqrt{x} + 3y\sqrt{y} + 3z\sqrt{z} + \sqrt{x} + \sqrt{y} + \sqrt{z} \ge 2\sqrt{3}$.
9. $\sqrt[3]{x^2(1 - x)} + \sqrt[3]{y^2(1 - y)} + \sqrt[3]{z^2(1 - z)} \le \sqrt[3]{2}$.
10. $x(1 - x) + y(1 - y) + z(1 - z) \le \dfrac{2}{3}$.
11. $\sqrt[3]{x} + \sqrt[3]{y} + \sqrt[3]{z} \le \sqrt[3]{9}$.
12. $\sqrt[3]{x^2y} + \sqrt[3]{y^2z} + \sqrt[3]{z^2x} \le 1$.

### Hướng dẫn giải

1. Áp dụng BĐT Cauchy cho ba số:
   $$x\sqrt{x} + x\sqrt{x} + \frac{1}{3}\sqrt{\frac{1}{3}} \ge 3\sqrt[3]{(\sqrt{x})^6 \cdot \left(\sqrt{\frac{1}{3}}\right)^3} = \sqrt{3}\,x.$$
   (Lưu ý: bản in có lỗi đánh máy $\sqrt[4]{3}x$, giá trị đúng là $\sqrt{3}\,x$ vì $3\cdot \frac{1}{\sqrt{3}} = \sqrt{3}$.) Cộng ba BĐT tương tự được $2(x\sqrt{x} + y\sqrt{y} + z\sqrt{z}) + \frac{1}{\sqrt{3}} \ge \sqrt{3}(x + y + z) = \sqrt{3} \Rightarrow x\sqrt{x} + y\sqrt{y} + z\sqrt{z} \ge \frac{1}{\sqrt{3}}$.
2. Áp dụng BĐT Cauchy:
   $$x^3 + \left(\frac{1}{3}\right)^3 + \left(\frac{1}{3}\right)^3 \ge 3\sqrt[3]{x^3\left(\frac{1}{3}\right)^6} = \frac{1}{3}x, \qquad x^2 + \left(\frac{1}{3}\right)^2 \ge 2\sqrt{x^2\left(\frac{1}{3}\right)^2} = \frac{2}{3}x.$$
   Cộng tương tự cho $y, z$ suy ra $x^3 + y^3 + z^3 + x^2 + y^2 + z^2 \ge \frac{4}{9}$.
3. Từ Bài toán 2 và Bài toán 1 có $x^3 + y^3 + z^3 \ge \frac{1}{9}$ và $x^4 + y^4 + z^4 \ge \frac{1}{27}$, nhân theo vế được $(x^3 + y^3 + z^3)(x^4 + y^4 + z^4) \ge \frac{1}{243}$.
4. Áp dụng BĐT Cauchy:
   $$xyz \le \left(\frac{x + y + z}{3}\right)^3 = \left(\frac{1}{3}\right)^3, \quad (1 - x)(1 - y)(1 - z) \le \left(\frac{3 - (x + y + z)}{3}\right)^3 = \left(\frac{2}{3}\right)^3.$$
   Nhân hai BĐT suy ra $xyz(1 - x)(1 - y)(1 - z) \le \frac{8}{27^2}$.
5. $\dfrac{1}{x} + \dfrac{1}{y} + \dfrac{1}{z} \ge \dfrac{3}{\sqrt[3]{xyz}} \ge \dfrac{3}{\frac{x + y + z}{3}} = 9$.
6. $\dfrac{1}{xyz} \ge \dfrac{1}{\left(\frac{x + y + z}{3}\right)^3} = 27$.
7. $\sqrt[n]{\dfrac{1}{x}} + \sqrt[n]{\dfrac{1}{y}} + \sqrt[n]{\dfrac{1}{z}} \ge 3\sqrt[3n]{\dfrac{1}{xyz}} \ge 3\sqrt[3n]{\dfrac{27}{(x + y + z)^3}} = 3\sqrt[n]{3}$.
8. $3x\sqrt{x} + \sqrt{x} \ge 2\sqrt{3x^2} = 2\sqrt{3}\,x$; cộng tương tự cho $y, z$ được $3x\sqrt{x} + 3y\sqrt{y} + 3z\sqrt{z} + \sqrt{x} + \sqrt{y} + \sqrt{z} \ge 2\sqrt{3}$.
9. $\sqrt[3]{(2x)^2(1 - x)} \le \dfrac{2x + 2x + 1 - x}{3} = \dfrac{3x + 1}{3}$; cộng tương tự cho $y, z$ được $\sqrt[3]{4}\left(\sqrt[3]{x^2(1-x)} + \sqrt[3]{y^2(1-y)} + \sqrt[3]{z^2(1-z)}\right) \le 2$, chia cho $\sqrt[3]{4}$ được điều phải chứng minh.
10. $x(1 - x) + y(1 - y) + z(1 - z) = -\left(x - \frac{1}{3}\right)^2 - \left(y - \frac{1}{3}\right)^2 - \left(z - \frac{1}{3}\right)^2 + \frac{1}{3}(x + y + z) + \frac{1}{3} \le \frac{2}{3}$.
11. $\sqrt[3]{\left(\frac{1}{3}\right)^2 x} = \sqrt[3]{\frac{1}{3}\cdot\frac{1}{3}\cdot x} \le \dfrac{x + \frac{1}{3} + \frac{1}{3}}{3}$; cộng tương tự cho $y, z$ được $\sqrt[3]{x} + \sqrt[3]{y} + \sqrt[3]{z} \le \sqrt[3]{9}$.
12. $\sqrt[3]{x^2y} \le \dfrac{x + x + y}{3}$; cộng tương tự cho hai số hạng còn lại được $\sqrt[3]{x^2y} + \sqrt[3]{y^2z} + \sqrt[3]{z^2x} \le 1$.
