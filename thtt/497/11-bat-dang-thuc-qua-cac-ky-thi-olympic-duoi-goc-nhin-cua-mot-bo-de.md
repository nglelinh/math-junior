---
layout: thtt_article
title: "Bất đẳng thức qua các kỳ thi Olympic dưới góc nhìn của một bổ đề"
slug: 11-bat-dang-thuc-qua-cac-ky-thi-olympic-duoi-goc-nhin-cua-mot-bo-de
section: "Phương pháp giải toán"
author: "Nguyễn Tuấn Anh (GV THPT chuyên Nguyễn Quang Diêu, Đồng Tháp)"
issue: 497
month: "11"
year: 2018
magazine_pages: "34–43"
pages: [42, 43, 44, 45, 46, 47, 48, 49, 50, 51]
lang: vi
permalink: /thtt/497/11-bat-dang-thuc-qua-cac-ky-thi-olympic-duoi-goc-nhin-cua-mot-bo-de/
---

<figure class="thtt-fig">
<img src="{{ '/public/thtt/497/photos/header-phuong-phap-giai-toan.webp' | relative_url }}" alt="Mục Phương pháp giải toán">
</figure>

Bài viết nêu lên 3 vấn đề xoay quanh một bổ đề quen thuộc:
- Giới thiệu bổ đề với cách chọn $m, k$ để áp dụng. Vì bổ đề khá chặt nên có nhiều bài viết xoay quanh nó, phần này người viết chỉ điểm lại với mục tiêu làm bật lên ý tưởng chọn $m, k$ vận dụng bổ đề (xem mục 2).
- Với một số bài toán khi áp dụng bổ đề, ta sẽ thu được không chỉ một đánh giá mà rất nhiều đánh giá khác nhau, có nghĩa sẽ có nhiều lời giải cho cùng một bài toán (xem mục 1 và 3).
- Một số hướng vận dụng với những bài toán có giả thiết khác nhiều so với bổ đề (xem mục 3).

Tất cả các vấn đề trên sẽ được thể hiện thông qua các bài toán BĐT trong các kỳ thi Olympic với những lời giải mới.

## 1. Bài toán mở đầu

**Thí dụ 1 (VMO – 2014).** *Với $x, y, z$ là các số thực dương, tìm giá trị lớn nhất của biểu thức:*

$$P = \frac{x^3 y^4 z^3}{(x^4+y^4)(xy+z^2)^3} + \frac{y^3 z^4 x^3}{(y^4+z^4)(yz+x^2)^3} + \frac{z^3 x^4 y^3}{(z^4+x^4)(zx+y^2)^3}.$$

**Lời giải và phân tích.** Không khó để dự đoán GTLN của $P$ là $\dfrac{3}{16}$, nên ta cần chứng minh $P \le \dfrac{3}{16}$. Trước tiên, ta có đánh giá:

$$\frac{x^3 y^4 z^3}{(x^4+y^4)(xy+z^2)^3} \le \frac{x^3 y^4 z^3}{8(x^4+y^4)(z^3 xy\sqrt{xy})} = \frac{x^{\frac{3}{2}} y^{\frac{5}{2}}}{8(x^4+y^4)} = \frac{\left(\dfrac{x}{y}\right)^{\frac{3}{2}}}{8\left[\left(\dfrac{x}{y}\right)^4 + 1\right]}.$$

Đánh giá tương tự cho hai đại lượng còn lại và đặt $a = \sqrt{\dfrac{x}{y}}; \; b = \sqrt{\dfrac{y}{z}}; \; c = \sqrt{\dfrac{z}{x}}$. Ta cần có:

$$\frac{a^3}{a^8+1} + \frac{b^3}{b^8+1} + \frac{c^3}{c^8+1} \le \frac{3}{2} \Leftrightarrow \frac{4a^8-6a^3+4}{3(a^8+1)} + \frac{4b^8-6b^3+4}{3(b^8+1)} + \frac{4c^8-6c^3+4}{3(c^8+1)} \ge 1,$$

với $a, b, c > 0 : abc = 1$. Sử dụng bổ đề quen thuộc sau:

**Bổ đề.** *Với $x, y, z$ dương thỏa mãn $xyz = 1$ và $m \in \mathbb{R}$ thì BĐT sau luôn đúng:*

$$\frac{1}{x^{2m} + x^m + 1} + \frac{1}{y^{2m} + y^m + 1} + \frac{1}{z^{2m} + z^m + 1} \ge 1. \qquad (*)$$

**Chứng minh bổ đề.** Sử dụng phép thế $x^m = \dfrac{bc}{a^2}; \; y^m = \dfrac{ca}{b^2}; \; z^m = \dfrac{ab}{c^2}$, bổ đề cần chứng minh được viết lại là:

$$\frac{a^4}{b^2c^2 + a^2bc + a^4} + \frac{b^4}{c^2a^2 + b^2ca + b^4} + \frac{c^4}{a^2b^2 + c^2ab + c^4} \ge 1.$$

Áp dụng BĐT Schwarz kết hợp với $abc(a+b+c) \le a^2b^2 + b^2c^2 + c^2a^2$, ta thu được:

$$\text{VT} \ge \frac{(a^2+b^2+c^2)^2}{a^4+b^4+c^4+abc(a+b+c)+a^2b^2+b^2c^2+c^2a^2} \ge \frac{(a^2+b^2+c^2)^2}{a^4+b^4+c^4+2(a^2b^2+b^2c^2+c^2a^2)} = 1.$$

Đẳng thức xảy ra khi và chỉ khi $a = b = c$ tức $x = y = z = 1$. $\blacksquare$

Quay lại bài toán ta có:

$$\frac{4a^8 - 6a^3 + 4}{3(a^8+1)} \ge \frac{1}{a^{-6} + a^{-3} + 1} = \frac{a^6}{a^6+a^3+1}$$

$$\Leftrightarrow (a-1)^2\left(a^{12}+2a^{11}+3a^{10}+8a^9+13a^8+12a^7+15a^6+18a^5+16a^4+14a^3+12a^2+8a+4\right) \ge 0.$$

BĐT cuối hiển nhiên đúng, cộng tương tự theo vế và áp dụng $(*)$ ta có $P \le \dfrac{3}{16}$, đẳng thức xảy ra khi $x = y = z$.

*Nhận xét.* Ngoài cách đánh giá trên, ta còn nhiều cách đánh giá khác nữa, chẳng hạn:
- $\dfrac{3a^8 - 4a^3 + 3}{3(a^8+1)} \ge \dfrac{1}{a^{-4} + a^{-2} + 1}$;
- $\dfrac{11a^8 - 18a^3 + 11}{6(a^8+1)} \ge \dfrac{1}{a^{-9} + a^{-9/2} + 1}$;
- $\dfrac{5a^8 - 8a^3 + 5}{3(a^8+1)} \ge \dfrac{1}{a^{-8} + a^{-4} + 1}$;
- $\dfrac{11a^8 - 20a^3 + 11}{3(a^8+1)} \ge \dfrac{1}{a^{-20} + a^{-10} + 1}$.

## 2. Áp dụng trực tiếp bổ đề

**Thí dụ 2 (Đăk Lăk, năm 2016 – 2017).** *Với $x, y, z$ là các số thực dương thỏa mãn $xyz = 1$, chứng minh rằng:*

$$\frac{1}{2+x} + \frac{1}{2+y} + \frac{1}{2+z} \le 1.$$

**Lời giải và phân tích.** Để áp dụng được bổ đề ta sẽ chọn cùng lúc $m, k$ với $k > 0$ sao cho đánh giá sau luôn đúng:

$$\frac{1}{3} - \frac{1}{2+x} + \frac{k}{3} - \frac{k}{x^{2m} + x^m + 1} \ge 0.$$

Để vế trái đạt cực trị tại $x = 1$, lấy đạo hàm tại $x = 1$:

$$\left(\frac{1}{3} - \frac{1}{2+x} + \frac{k}{3} - \frac{k}{x^{2m}+x^m+1}\right)'_{x=1} = 0 \Leftrightarrow \frac{1}{9} = \frac{-km}{3} \Leftrightarrow m = \frac{-1}{3k}.$$

Cho $x \to +\infty$ ta cần $\dfrac{1}{3} + \dfrac{k}{3} \ge k \Leftrightarrow k \le \dfrac{1}{2}$; cho $x \to 0^+$ ta cần $\dfrac{1}{3} - \dfrac{1}{2} + \dfrac{k}{3} \ge 0 \Leftrightarrow k \ge \dfrac{1}{2}$. Tóm lại $k = \dfrac{1}{2}$ là giá trị cần tìm. Kiểm tra lại bằng biến đổi tương đương:

$$\frac{1}{3} - \frac{1}{2+x} + \frac{1}{6} \ge \frac{1}{2\left(x^{-4/3} + x^{-2/3} + 1\right)} \Leftrightarrow \frac{\left(\sqrt[3]{x} - 1\right)^2 x}{2\left(\sqrt[3]{x^4} + \sqrt[3]{x^2} + 1\right)(x+2)} \ge 0.$$

Cộng theo vế với $y, z$ và dùng $(*)$ ta có điều phải chứng minh. Đẳng thức xảy ra khi $x = y = z = 1$.

**Thí dụ 3 (MEMO – 2012).** *Với $x, y, z > 0, \; xyz = 1$, chứng minh rằng:* $\sqrt{16x^2+9} + \sqrt{16y^2+9} + \sqrt{16z^2+9} \ge 4(x+y+z) + 3$.
*Hướng dẫn giải.* Tìm được duy nhất $k = 3$ và có đánh giá $\sqrt{16x^2+9} - 4x - 1 + \dfrac{3}{3} \ge \dfrac{3}{x^{8/5}+x^{4/5}+1}$. Đặt $a = \sqrt[5]{x}$, đánh giá tương đương $3a^4(a-1)^2(3a^{10}+6a^9+9a^8+4a^7+5a^6+6a^5+7a^4+2a^2+4a+6) \ge 0$.

**Thí dụ 4 (India Postals 2015).** *Với $x, y, z > 0, \; xyz = 1$, chứng minh rằng:* $\sqrt{\dfrac{x}{x+8}} + \sqrt{\dfrac{y}{y+8}} + \sqrt{\dfrac{z}{z+8}} \ge 1$.
*Hướng dẫn giải.* Sử dụng đánh giá $\sqrt{\dfrac{x}{x+8}} \ge \dfrac{1}{x^{-8/9}+x^{-4/9}+1}$. Đặt $a = \sqrt[9]{x}$, đưa về $(a-1)^2 M \ge 0$ với $M = 2a^{10}+4a^9+6a^8+8a^7+13a^6+10a^5+7a^4+4a^3+3a^2+2a+1$.

**Thí dụ 5 (JBMO – Macedonia TST 2013).** *Với $x, y, z > 0, \; xyz = 1$, chứng minh rằng:* $\dfrac{1}{2}(\sqrt{x}+\sqrt{y}+\sqrt{z}) + \dfrac{1}{1+x} + \dfrac{1}{1+y} + \dfrac{1}{1+z} \ge 3$.
*Hướng dẫn giải.* Sử dụng đánh giá $\dfrac{1}{2}\sqrt{x} + \dfrac{1}{1+x} - 1 + \dfrac{k}{3} \ge \dfrac{k}{x^0+x^0+1} \Leftrightarrow \dfrac{(\sqrt{x}-1)^2\sqrt{x}}{2(x+1)} \ge 0$.

**Thí dụ 6 (Olympic 30/4 – 2018).** *Với $x, y, z > 0, \; xyz = 1$, chứng minh rằng:* $\sqrt{x^2-x+1} + \sqrt{y^2-y+1} + \sqrt{z^2-z+1} \ge x + y + z$.
*Hướng dẫn giải.* Sử dụng đánh giá $\sqrt{x^2-x+1} - x + \dfrac{1}{2} \ge \dfrac{3}{2(x^2+x+1)} \Leftrightarrow \dfrac{3(x^2-x)^2}{4(x^2+x+1)^2} \ge 0$.

## 3. Một số hướng khai thác bổ đề qua các bài toán Olympic

### Hướng 1. Làm mạnh giả thiết bài toán

**Thí dụ 7 (Tuymaada MO 2014).** *Với $x, y, z > 0$ thỏa mãn $\dfrac{1}{x} + \dfrac{1}{y} + \dfrac{1}{z} = 3$, chứng minh rằng:* $\dfrac{1}{\sqrt{x^3+1}} + \dfrac{1}{\sqrt{y^3+1}} + \dfrac{1}{\sqrt{z^3+1}} \le \dfrac{3}{\sqrt{2}}$.
*Lời giải và phân tích.* Từ giả thiết ta thấy $xyz \ge 1$ nên tồn tại $x' \le x$ sao cho $x'yz = 1$, quy về chứng minh với $x'yz = 1$. Áp dụng tìm $m, k$ được $3\sqrt{2}-3 \le k \le \dfrac{3}{2}$. Chọn $k = \dfrac{3}{2}$, đặt $a = \sqrt{x'}$, đánh giá $\dfrac{3}{2} - \sqrt{\dfrac{2}{x'^3+1}} \ge \dfrac{3}{2(x'^{-3}+x'^{-3/2}+1)}$ tương đương $(a^3-1)^2(a^6+4a^3+1) \ge 0$.

**Thí dụ 8 (Bosnia and Herzegovina – TST 2015).** *Với $x, y, z > 0$ thỏa mãn $x+y+z \le 3$, tìm GTNN của $P = \dfrac{x+1}{x(x+2)} + \dfrac{y+1}{y(y+2)} + \dfrac{z+1}{z(z+2)}$.*
*Hướng dẫn giải.* Làm mạnh về $xyz = 1$, chứng minh $P \ge 2$ bằng đánh giá $\dfrac{x+1}{x(x+2)} - \dfrac{2}{3} + \dfrac{k}{3} \ge \dfrac{k}{x^{\frac{10}{3k}}+x^{\frac{5}{3k}}+1}$ với $k \ge 2$ (chẳng hạn $k = 5$ hoặc $k = 10$).

### Hướng 2. Mở rộng điều kiện của bổ đề

Với $m > 0$, $y = \dfrac{1}{x^{2m}+x^m+1}$ là hàm giảm nên bổ đề đúng với mọi $xyz \le 1$; tương tự với $m < 0$, bổ đề đúng với mọi $xyz \ge 1$.

**Thí dụ 9 (Nghệ An, năm 2011 – 2012).** *Với $x, y, z > 0$ thỏa mãn $xyz \le 1$, tìm GTLN của:* $P = \sqrt[3]{\dfrac{x^2+x}{x^2+x+1}} + \sqrt[3]{\dfrac{y^2+y}{y^2+y+1}} + \sqrt[3]{\dfrac{z^2+z}{z^2+z+1}}$.
*Lời giải.* Chứng minh $P \le \sqrt[3]{18}$ bằng cách chọn $k = \dfrac{1}{2}$ trong đánh giá $1 - \sqrt[3]{\dfrac{3(x^2+x)}{2(x^2+x+1)}} + \dfrac{1}{6} \ge \dfrac{1}{2(x^2+x+1)} \Leftrightarrow \dfrac{(x^2+x-2)^2(19x^2+19x+16)}{216(x^2+x+1)^3} \ge 0$.

**Thí dụ 10 (China Northern MO 2006).** *Với $x, y, z > 0, \; x+y+z = 3$, chứng minh:* $\dfrac{x^2+9}{2x^2+(y+z)^2} + \dfrac{y^2+9}{2y^2+(z+x)^2} + \dfrac{z^2+9}{2z^2+(x+y)^2} \le 5$.
*Hướng dẫn giải.* Chọn $k = 1$: $\dfrac{5}{3} - \dfrac{x^2+9}{2x^2+(3-x)^2} + \dfrac{1}{3} \ge \dfrac{1}{x^2+x+1} \Leftrightarrow \dfrac{x(x-1)^2(5x+3)}{3(x^2+x+1)(3x^2-6x+9)} \ge 0$.

**Thí dụ 11 (Olympic chuyên KHTN 2016).** *Với $x, y, z > 0$ thỏa mãn $xy+yz+zx+2xyz = 1$, chứng minh:* $\dfrac{x(x+1)}{(2x+1)^2} + \dfrac{y(y+1)}{(2y+1)^2} + \dfrac{z(z+1)}{(2z+1)^2} \le \dfrac{9}{16}$.
*Lời giải.* Đổi biến $x = \dfrac{a}{2}, y = \dfrac{b}{2}, z = \dfrac{c}{2} \Rightarrow abc \le 1$, dùng đánh giá với $k = \dfrac{3}{4}$: $\dfrac{3}{4} - \dfrac{a(a+2)}{(a+1)^2} + \dfrac{1}{4} \ge \dfrac{3}{4(a^2+a+1)} \Leftrightarrow \dfrac{(a-1)^2}{4(a+1)^2(a^2+a+1)} \ge 0$.

### Hướng 3. Chuẩn hóa

**Thí dụ 12 (Dự bị – Yên Bái, năm 2015 – 2016).** *Với $x, y, z > 0$, tìm GTLN của $P = \dfrac{\sqrt{yz}}{x+3\sqrt{yz}} + \dfrac{\sqrt{zx}}{y+3\sqrt{zx}} + \dfrac{\sqrt{xy}}{z+3\sqrt{xy}}$.*
*Hướng dẫn giải.* Chuẩn hóa $xyz = 1$, cần chứng minh $\sum \dfrac{1}{\sqrt{x^3}+3} \le \dfrac{3}{4}$. Với $k = \dfrac{3}{8}$, đặt $a = \sqrt[4]{x^3}$ ta có $\dfrac{1}{4} - \dfrac{1}{a^2+3} + \dfrac{1}{8} \ge \dfrac{3a^2}{8(a^2+a+1)} \Leftrightarrow \dfrac{(a-1)^2(3a+1)}{8(a^2+3)(a^2+a+1)} \ge 0$. GTLN bằng $\dfrac{3}{4}$.

**Thí dụ 13 (IMO – 2001).** *Với $x, y, z > 0$, chứng minh:* $\dfrac{x}{\sqrt{x^2+8yz}} + \dfrac{y}{\sqrt{y^2+8zx}} + \dfrac{z}{\sqrt{z^2+8xy}} \ge 1$.
*Hướng dẫn giải.* Chuẩn hóa $xyz = 1$, dùng đánh giá $\dfrac{x}{\sqrt{x^2+\frac{8}{x}}} \ge \dfrac{1}{x^{-8/3}+x^{-4/3}+1}$ (đặt $a = \sqrt[3]{x}$ đưa về $(a-1)^2 M \ge 0$).

**Thí dụ 14 (Romania 1997).** *Với $x, y, z > 0$, chứng minh:* $\dfrac{x^2}{x^2+2yz} + \dfrac{y^2}{y^2+2zx} + \dfrac{z^2}{z^2+2xy} \ge 1 \ge \dfrac{yz}{x^2+2yz} + \dfrac{zx}{y^2+2zx} + \dfrac{xy}{z^2+2xy}$.
*Hướng dẫn giải.* Chuẩn hóa $xyz = 1$, dùng $\dfrac{x^2}{x^2+\frac{2}{x}} \ge \dfrac{x^4}{x^4+x^2+1}$ cho vế trái và $\dfrac{1}{3} - \dfrac{1}{x^3+2} + \dfrac{1}{6} \ge \dfrac{x^4}{2(x^4+x^2+1)}$ cho vế phải.

### Hướng 4. Phân chia trường hợp

**Thí dụ 15 (Gazeta Matematica, Seria A, 2004).** *Với $x, y, z > 0$, chứng minh:* $\sqrt{\dfrac{x}{4x+5y}} + \sqrt{\dfrac{y}{4y+5z}} + \sqrt{\dfrac{z}{4z+5x}} \le 1$.
*Lời giải và phân tích.* Đưa về $\sum \sqrt{\dfrac{1}{4+5x}} \le 1$ với $xyz = 1$.
- TH1: $0 < x, y, z \le 2$. Sử dụng đánh giá $\dfrac{1}{3} - \sqrt{\dfrac{1}{4+5x}} + \dfrac{5}{18} \ge \dfrac{5\sqrt[3]{x^2}}{6(\sqrt[3]{x^2}+\sqrt[3]{x}+1)}$, đặt $a = \sqrt[3]{x} \le \sqrt[3]{2}$ kiểm tra trực tiếp luôn đúng.
- TH2: Tồn tại một giá trị lớn hơn $2$, giả sử là $z \Rightarrow xy \le \dfrac{1}{2}$. Áp dụng $\dfrac{1}{\sqrt{1+a^2}} + \dfrac{1}{\sqrt{1+b^2}} \le \dfrac{2}{\sqrt{1+ab}}$ (với $ab \le 1$) đưa về BĐT 1 biến $z$: $2\sqrt{\dfrac{1}{4+5\sqrt{1/z}}} + \sqrt{\dfrac{1}{4+5z}} \le 1$.

### Hướng 5. Kết hợp với các kỹ thuật phụ

**Thí dụ 16 (Thanh Hóa, vòng 2 năm 2016 – 2017).** *Với $x, y, z > 0$ thỏa mãn $\dfrac{1}{x}+\dfrac{1}{y}+\dfrac{1}{z} = x+y+z$, chứng minh:* $\sum \dfrac{1}{(2xy+yz+zx)^2} \le \dfrac{3}{16x^2y^2z^2}$.
*Lời giải.* Đổi $(x,y,z) \to (1/x, 1/y, 1/z)$, thuần nhất hóa rồi chuẩn hóa $x+y+z = 3$, quy về $\sum\left(\dfrac{1}{x} - \dfrac{16}{(3+x)^2}\right) \ge 0$. Với $k = \dfrac{3}{2}$, có $\dfrac{1}{x} - \dfrac{16}{(3+x)^2} + \dfrac{1}{2} \ge \dfrac{3}{2(x^2+x+1)} \Leftrightarrow \dfrac{(x-1)^2(x^3+11x^2+16x+18)}{x(x+3)^2(x^2+x+1)} \ge 0$.

**Thí dụ 17 (Quảng Bình, năm 2016).** *Với $x, y, z > 0$ thỏa mãn $(x+y)(y+z)(z+x) = 1$, tìm GTNN của:* $P = \sum \dfrac{\sqrt{x^2-xy+y^2}}{\sqrt{xy+1}}$.
*Hướng dẫn giải.* Đánh giá $\dfrac{\sqrt{x^2-xy+y^2}}{\sqrt{xy+1}} \ge \dfrac{x+y}{x+y+2}$. Đặt $a=x+y, b=y+z, c=z+x \Rightarrow abc=1$, dùng $\dfrac{a}{a+2} \ge \dfrac{1}{a^{-4/3}+a^{-2/3}+1}$ suy ra $\min P = 1$ tại $x=y=z=\dfrac{1}{2}$.

**Thí dụ 18 (MEMO – 2012).** *Chứng minh lại Thí dụ 3 bằng đánh giá phụ Cauchy:* $\sqrt{16x^2+9} - 4x = \dfrac{9}{\sqrt{16x^2+9}+4x} \ge \dfrac{2x+3}{2x^2+2x+1}$, rồi áp dụng $\dfrac{2x+3}{2x^2+2x+1} \ge \dfrac{3}{x^{8/5}+x^{4/5}+1}$.

**Thí dụ 19 (Tây Ninh – 2017).** *Với $x, y, z > 0, \; xyz = 1$, chứng minh:* $\sum \dfrac{1}{\sqrt[4]{x^3+2y^3+6}} \le \sqrt{3}$.
*Lời giải.* Dùng $(a+b+c)^4 \le 3^3(a^4+b^4+c^4)$ và Schwarz $\dfrac{9}{x^3+2y^3+6} \le \dfrac{1}{x^3+2} + \dfrac{2}{y^3+2}$, quy về $\sum \dfrac{1}{x^3+2} \le 1$, rồi dùng $\dfrac{1}{3} - \dfrac{1}{x^3+2} + \dfrac{1}{6} \ge \dfrac{1}{2(x^{-4}+x^{-2}+1)}$.

**Thí dụ 20 (RMO Mumbai 2016).** *Với $x, y, z > 0$ thỏa mãn $\dfrac{x}{x+1} + \dfrac{y}{y+1} + \dfrac{z}{z+1} = 1$, chứng minh $xyz \le \dfrac{1}{8}$.*
*Hướng dẫn giải.* Đặt $x=\dfrac{a}{2}, y=\dfrac{b}{2}, z=\dfrac{c}{2}$, phản chứng $abc > 1$, dùng $\dfrac{a}{2+a} \ge \dfrac{1}{a^{-4/3}+a^{-2/3}+1}$ suy ra $\sum \dfrac{a}{2+a} > 1$, mâu thuẫn.

### Mở rộng số lượng biến ($n$ biến)

Với $a_1, a_2, \dots, a_n > 0$ có tích bằng $1$: $\displaystyle\sum_{i=1}^n \frac{1}{a_i^{n-1} + a_i^{n-2} + \dots + a_i + 1} \ge 1$.

- **Thí dụ 21 (China – 2004).** Với $x, y, z, t > 0, \; xyzt = 1$: $\sum \dfrac{1}{(1+x)^2} \ge 1$ (dùng $\dfrac{1}{(1+x)^2} \ge \dfrac{1}{x^2+\sqrt[3]{x^4}+\sqrt[3]{x^2}+1}$).
- **Thí dụ 22 (Latvia – 2002).** Với $x, y, z, t > 0, \; \sum \dfrac{1}{1+x^4} = 1$: $xyzt \ge 3$ (đổi biến $x = \sqrt[4]{3}\,a$, phản chứng kết hợp $\dfrac{1}{1+3a^4} \ge \dfrac{1}{a^3+a^2+a+1}$).

## 4. Kết luận & BĐT Cauchy 3 biến

**Thí dụ 23 (BĐT Cauchy cho 3 biến).** *Với $x, y, z > 0$, chứng minh $x+y+z \ge 3\sqrt[3]{xyz}$.*
*Lời giải.* Chuẩn hóa $xyz = 1$, dùng $x \ge \dfrac{3x^2}{x^2+x+1} \Leftrightarrow \dfrac{x(x-1)^2}{x^2+x+1} \ge 0$, cộng theo vế và áp dụng bổ đề $(*)$ ta có $x+y+z \ge 3$.

## 5. Bài tập đề nghị

1. *(ĐH khối A – 2003)* Với $x, y, z > 0, \; x+y+z \le 1$, chứng minh $\sqrt{x^2+\frac{1}{x^2}} + \sqrt{y^2+\frac{1}{y^2}} + \sqrt{z^2+\frac{1}{z^2}} \ge \sqrt{82}$.
2. *(China Western MO 2004)* Với $x, y, z > 0$, chứng minh $1 < \dfrac{x}{\sqrt{x^2+y^2}} + \dfrac{y}{\sqrt{y^2+z^2}} + \dfrac{z}{\sqrt{z^2+x^2}} \le \dfrac{3\sqrt{2}}{2}$.
3. *(Mediterranean MO – 2009)* Với $x, y, z > 0$, chứng minh $\sum \dfrac{xy}{x^2+xy+y^2} \le \sum \dfrac{x}{2x+y}$.
4. *(Irish MO – 2010)* Với $x, y, z > 0, \; x+y+z = 1$, chứng minh $xy+yz+zx \ge 9xyz$.
5. *(Bulgaria MO 2013)* Với $x, y, z \in \left[0; \dfrac{\pi}{2}\right)$ sao cho $\tan x + \tan y + \tan z \le 3$, chứng minh $\cos 2x + \cos 2y + \cos 2z \ge 0$.
6. *(Azerbaijan NMO 2015)* Với $x, y, z > 0, \; xyz = \dfrac{1}{8}$, chứng minh $x^2+y^2+z^2+x^2y^2+y^2z^2+z^2x^2 \ge \dfrac{15}{16}$.
7. *(Chọn đội Olympic 30/4 – THPT chuyên Lê Hồng Phong – TP.HCM 2018)* Với $x, y, z > 0, \; xyz = 1$, chứng minh $\sum \dfrac{1}{(1+x)^2} \ge \max\left\{\dfrac{3}{4}; \dfrac{1}{(1+z)^2} + \dfrac{1}{1+xy}\right\}$.
8. *(Chọn đội Olympic 30/4 – THPT chuyên Phan Ngọc Hiển – Cà Mau 2018)* Với $x, y, z > 0, \; x^2+y^2+z^2 = 12$, tìm GTNN của $P = \dfrac{1}{\sqrt{1+x^3}} + \dfrac{1}{\sqrt{1+y^3}} + \dfrac{1}{\sqrt{1+z^3}}$.
9. *(Mathematical Communication)* Với $x, y, z > 0, \; xyz = 1$, chứng minh $(x^4+y^4)(y^4+z^4)(z^4+x^4) \ge (x^3+y^3)(y^3+z^3)(z^3+x^3)$.
10. *(TH&TT – T9/460)* Với $x, y, z > 0, \; xyz \ge 1$, chứng minh $\dfrac{x^4y^2z^2}{yz+1} + \dfrac{x^2y^4z^2}{zx+1} + \dfrac{x^2y^2z^4}{xy+1} \ge \dfrac{3}{2}$.
11. *(AMM – 2016)* Với $x, y, z > 0, \; xyz = 1$, chứng minh $\sqrt{\dfrac{x+1}{x^2-x+1}} + \sqrt{\dfrac{y+1}{y^2-y+1}} + \sqrt{\dfrac{z+1}{z^2-z+1}} \le 3\sqrt{2}$.
12. *(Crux Mathematicorum)* Với $x, y, z > 0, \; xyz = 1$, chứng minh $\dfrac{x}{x^2+x+1} + \dfrac{y}{y^2+y+1} + \dfrac{z}{z^2+z+1} \le \dfrac{1}{x+2} + \dfrac{1}{y+2} + \dfrac{1}{z+2}$.
