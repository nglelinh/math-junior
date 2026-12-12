---
layout: thtt_article
title: "Sử dụng phương pháp tham số hóa hữu tỷ để giải một số dạng phương trình, hệ phương trình điển hình"
slug: "02-su-dung-phuong-phap-tham-so-hoa-huu-ty"
section: "Diễn đàn dạy học toán"
author: "Phạm Văn Sơn (GV THCS Nguyễn Quang Bích, Tam Nông, Phú Thọ)"
issue: 523
month: 1
year: 2021
magazine_pages: "5–10"
pages: "5–10"
lang: vi
permalink: /thtt/523/02-su-dung-phuong-phap-tham-so-hoa-huu-ty/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/523/photos/sec-dien-dan.webp' | relative_url }}" alt="Chuyên mục Diễn đàn dạy học toán">
</figure>

Trong quá trình giải toán ta gặp không ít phương trình, hệ phương trình từ dễ đến khó và các cách giải cũng rất đa dạng và phong phú. Tham số hóa là một phương pháp không còn xa lạ với học sinh được sử dụng vào các bài toán như chọn điểm rơi trong chứng minh bất đẳng thức, số học,... Trong bài viết này tác giả xin mạnh dạn trình bày phương pháp tham số hữu tỷ để giải một số dạng phương trình, hệ phương trình điển hình.

## 1. Tham số hóa hữu tỷ để giải phương trình bậc 4: $x^4 + bx^3 + cx^2 + dx + e = 0$ ($b, c, d, e$ là các số thực cho trước)

Trước hết ta biến đổi:
$$x^4 + bx^3 + cx^2 + dx + e = 0$$
$$\Leftrightarrow x^4 + bx^3 + \frac{b^2}{4}x^2 = \left(-c + \frac{b^2}{4}\right)x^2 - dx - e$$
$$\Leftrightarrow \left(x^2 + \frac{b}{2}x\right)^2 = \left(-c + \frac{b^2}{4}\right)x^2 - dx - e.$$

Đặt $y = x^2 + \dfrac{b}{2}x$, ta có:
$$\begin{cases} y^2 = \left(-c + \dfrac{b^2}{4}\right)x^2 - dx - e \\ y = x^2 + \dfrac{b}{2}x. \end{cases}$$

Nhân phương trình thứ hai với số $(2m)$ rồi cộng từng vế vào phương trình thứ nhất, sau đó tạo ra hằng đẳng thức ở hai vế:
$$y^2 + 2my = \left(-c + \frac{b^2}{4} + 2m\right)x^2 + (-d + mb)x - e$$
$$\Leftrightarrow (y + m)^2 = \left(-c + \frac{b^2}{4} + 2m\right)x^2 + (-d + mb)x - e + m^2 \quad (*).$$

Ta chọn $m$ thích hợp để vế phải $(*)$ là một bình phương $(Ax + B)^2$, muốn vậy: $\Delta_x = 0$ ($\Delta'_x = 0$) hay
$$(-d + mb)^2 - 4\left(-c + \frac{b^2}{4} + 2m\right)(-e + m^2) = 0.$$

Công việc còn lại là giải phương trình bậc ba ẩn $m$ để tìm xem có $m$ hữu tỷ thích hợp hay không? Nếu có ta thường chọn $m$ là các số hữu tỷ khác $0$. Khi đó phương trình $(*)$ trở thành:
$$(y + m)^2 = (Ax + B)^2 \quad \text{hoặc} \quad (y + m)^2 = -(Ax + B)^2$$
$$\Leftrightarrow (y + m)^2 = (Ax + B)^2 \quad \text{hoặc} \quad (y + m)^2 + (Ax + B)^2 = 0$$
$$\Leftrightarrow y + m = \pm(Ax + B) \quad \text{hoặc} \quad y + m = Ax + B = 0.$$

Đến đây bài toán giải phương trình bậc bốn được quy về giải các phương trình bậc hai. Việc làm xuất hiện hệ tạm thời như trên kết hợp phương pháp tham số hóa hữu tỷ giúp giải quyết hiệu quả các bài phương trình bậc bốn nếu như ta chọn được $m$ hữu tỷ. Ta cùng xét thí dụ sau.

**Thí dụ 1.** *Giải phương trình:* $x^4 - 4x^3 - 10x^2 + 37x - 14 = 0.$

**Phân tích.** Trước hết ta biến đổi:
$$x^4 - 4x^3 - 10x^2 + 37x - 14 = 0$$
$$\Leftrightarrow x^4 - 4x^3 + 4x^2 = 14x^2 - 37x + 14$$
$$\Leftrightarrow (x^2 - 2x)^2 = 14x^2 - 37x + 14.$$

Đặt $y = x^2 - 2x$, ta có: $\begin{cases} y^2 = 14x^2 - 37x + 14 \\ y = x^2 - 2x. \end{cases}$

Nhân phương trình thứ hai với số $(2m)$ rồi cộng từng vế vào phương trình thứ nhất:
$$\begin{cases} y^2 + 2my = (14 + 2m)x^2 + (-37 - 4m)x + 14 \\ 2my = 2mx^2 - 4mx \end{cases}$$
$$\Rightarrow y^2 + 2my = (14 + 2m)x^2 + (-37 - 4m)x + 14$$
$$\Leftrightarrow (y + m)^2 = (14 + 2m)x^2 + (-37 - 4m)x + 14 + m^2 \quad (1).$$

Ta chọn $m$ thích hợp để vế phải (1) là một bình phương, muốn vậy: $\Delta_x = 0$ hay
$$(-37 - 4m)^2 - 4(14 + 2m)(14 + m^2) = 0 \Leftrightarrow -8m^3 - 40m^2 + 184m + 585 = 0.$$
Ta chọn được $m = \dfrac{-5}{2}$.

**Ta có lời giải như sau:**
$$x^4 - 4x^3 - 10x^2 + 37x - 14 = 0 \Leftrightarrow x^4 - 4x^3 + 4x^2 = 14x^2 - 37x + 14 \Leftrightarrow (x^2 - 2x)^2 = 14x^2 - 37x + 14.$$
Đặt $y = x^2 - 2x$, ta có:
$$\begin{cases} y^2 = 14x^2 - 37x + 14 \\ y = x^2 - 2x \end{cases} \Leftrightarrow \begin{cases} y^2 = 14x^2 - 37x + 14 \\ -5y = -5x^2 + 10x \end{cases}$$
$$\Leftrightarrow \begin{cases} y^2 = 14x^2 - 37x + 14 \\ y^2 - 5y = 9x^2 - 27x + 14 \end{cases} \Leftrightarrow \begin{cases} y^2 = 14x^2 - 37x + 14 \\ \left(y - \dfrac{5}{2}\right)^2 = 9x^2 - 27x + \dfrac{81}{4} \end{cases}$$
$$\Rightarrow \left(y - \frac{5}{2}\right)^2 = \left(3x - \frac{9}{2}\right)^2 \Leftrightarrow y - \frac{5}{2} = \pm\left(3x - \frac{9}{2}\right)$$
$$\Leftrightarrow x^2 - 5x + 2 = 0 \quad \text{hoặc} \quad x^2 + x - 7 = 0.$$

- $x^2 - 5x + 2 = 0 \Leftrightarrow x = \dfrac{5 \pm \sqrt{17}}{2}.$
- $x^2 + x - 7 = 0 \Leftrightarrow x = \dfrac{-1 \pm \sqrt{29}}{2}.$

Vậy phương trình có tập nghiệm: $S = \left\{\dfrac{5 \pm \sqrt{17}}{2}; \dfrac{-1 \pm \sqrt{29}}{2}\right\}.$

*Nhận xét.* Bằng cách đặt ẩn phụ kết hợp tham số hóa hữu tỷ ta có thể giải phương trình bậc bốn nếu như chọn được $m$ hữu tỷ thích hợp. Ta cũng có thể sử dụng phương pháp tham số hóa hữu tỷ để giải hệ phương trình.

## 2. Tham số hóa hữu tỷ để giải hệ phương trình

**Thí dụ 2.** *Giải hệ phương trình:*
$$\begin{cases} x^2 - 12y - 6 = 0 & (2a) \\ 2y^2 - x + 1 = 0 & (2b). \end{cases}$$

**Phân tích.** Nhân $2$ vế phương trình (2a) với $m$ rồi cộng từng vế với phương trình (2b) sau đó tạo ra hằng đẳng thức ở hai vế:
$$mx^2 - 12my - 6m + 2y^2 - x + 1 = 0$$
$$\Leftrightarrow 2y^2 - 12my = -mx^2 + x - 1 + 6m$$
$$\Leftrightarrow 4y^2 - 24my = -2mx^2 + 2x - 2 + 12m$$
$$\Leftrightarrow (2y - 6m)^2 = -2mx^2 + 2x + 36m^2 + 12m - 2 \quad (2c).$$

Để vế phải (2c) có dạng hằng đẳng thức $(Ax + B)^2$, ta chọn $m$ thích hợp để $\Delta'_x = 0$ hay
$$1 + 2m(36m^2 + 12m - 2) = 0 \Leftrightarrow 72m^3 + 24m^2 - 4m + 1 = 0.$$
Ta chọn được $m = \dfrac{-1}{2}$.

**Ta có lời giải:**
$$\begin{cases} x^2 - 12y - 6 = 0 \\ 2y^2 - x + 1 = 0 \end{cases} \Leftrightarrow \begin{cases} \dfrac{-1}{2}x^2 + 6y + 3 = 0 \\ 2y^2 - x + 1 = 0 \end{cases} \Leftrightarrow \begin{cases} \dfrac{-1}{2}x^2 + 6y + 3 = 0 \\ \dfrac{-1}{2}x^2 + 6y + 3 + 2y^2 - x + 1 = 0 \end{cases}$$
$$\Rightarrow \frac{-1}{2}x^2 + 6y + 3 + 2y^2 - x + 1 = 0 \Leftrightarrow x^2 - 12y - 6 - 4y^2 + 2x - 2 = 0$$
$$\Leftrightarrow (2y + 3)^2 = x^2 + 2x + 1 \Leftrightarrow (2y + 3)^2 = (x + 1)^2 \Leftrightarrow 2y + 3 = \pm(x + 1)$$
$$\Leftrightarrow y = \frac{x - 2}{2} \quad \text{hoặc} \quad y = \frac{-x - 4}{2}.$$

Thế trở lại phương trình (2a), ta được:
$$\begin{cases} x^2 - 6x + 6 = 0 \\ y = \dfrac{x - 2}{2} \end{cases} \quad \text{hoặc} \quad \begin{cases} x^2 + 6x + 18 = 0 \\ y = \dfrac{-x - 4}{2} \end{cases} \quad (\text{vô nghiệm})$$
$$\Leftrightarrow \begin{cases} x = 3 + \sqrt{3} \\ y = \dfrac{x - 2}{2} \end{cases} \quad \text{hoặc} \quad \begin{cases} x = 3 - \sqrt{3} \\ y = \dfrac{x - 2}{2} \end{cases}$$
$$\Leftrightarrow \begin{cases} x = 3 + \sqrt{3} \\ y = \dfrac{1 + \sqrt{3}}{2} \end{cases} \quad \text{hoặc} \quad \begin{cases} x = 3 - \sqrt{3} \\ y = \dfrac{1 - \sqrt{3}}{2}. \end{cases}$$

*Nhận xét.* Bằng cách tham số hóa hữu tỷ kết hợp phương pháp cộng ta giải quyết được dạng hệ này. Ta tiếp tục phương pháp tham số hóa hữu tỷ để giải phương trình vô tỷ có thể đưa được về dạng hệ phương trình.

## 3. Tham số hóa để giải phương trình vô tỷ

**Thí dụ 3.** *Giải phương trình:* $(3x + 1)\sqrt{2x^2 - 1} = 5x^2 + \dfrac{3x}{2} - 3 \quad (3).$

**Phân tích.** ĐK: $2x^2 - 1 \ge 0 \Leftrightarrow |x| \ge \dfrac{1}{\sqrt{2}}.$

Đặt $\sqrt{2x^2 - 1} = y \ge 0$, phương trình (3) trở thành:
$$\begin{cases} y^2 = 2x^2 - 1 & (3a) \\ (3x + 1)y = 5x^2 + \dfrac{3x}{2} - 3 & (3b). \end{cases}$$

Nhân phương trình (3b) với $2m$ rồi cộng vào phương trình (3a):
$$y^2 + 2m(3x + 1)y = (10m + 2)x^2 + 3mx - 6m - 1$$
$$\Leftrightarrow y^2 + 2m(3x + 1)y + m^2(3x + 1)^2 = (9m^2 + 10m + 2)x^2 + (3m + 6m^2)x - 6m - 1 + m^2$$
$$\Leftrightarrow (y + 3mx + m)^2 = (9m^2 + 10m + 2)x^2 + (3m + 6m^2)x - 6m - 1 + m^2 \quad (3c).$$

Ta chọn $m$ thích hợp để vế phải (3c) là một bình phương $(Ax + B)^2$, muốn vậy $\Delta_x = 0$ hay
$$(3m + 6m^2)^2 - 4(9m^2 + 10m + 2)(-6m - 1 + m^2) = 0$$
$$\Leftrightarrow 212m^3 + 277m^2 + 88m + 8 = 0 \Rightarrow m = \frac{-1}{4}.$$

Thay vào (3c), ta có:
$$\left(y - \frac{3}{4}x - \frac{1}{4}\right)^2 = \frac{1}{16}x^2 - \frac{3}{8}x + \frac{9}{16}$$
$$\Leftrightarrow (4y - 3x - 1)^2 = (x - 3)^2 \Leftrightarrow 4y - 3x - 1 = \pm(x - 3)$$
$$\Leftrightarrow y = \frac{x}{2} + 1 \quad \text{hoặc} \quad y = x - \frac{1}{2}.$$

- $y = \dfrac{x}{2} + 1 \Rightarrow \sqrt{2x^2 - 1} = \dfrac{x}{2} + 1$
$$\Leftrightarrow \begin{cases} 2x^2 - 1 = \dfrac{x^2}{4} + x + 1 \\ \dfrac{x}{2} + 1 \ge 0 \end{cases} \Leftrightarrow \begin{cases} 7x^2 - 4x - 8 = 0 \\ x \ge -2 \end{cases} \Leftrightarrow x = \frac{2 \pm 2\sqrt{15}}{7} \quad (\text{thỏa mãn ĐK}).$$

- $y = x - \dfrac{1}{2} \Rightarrow \sqrt{2x^2 - 1} = x - \dfrac{1}{2}$
$$\Leftrightarrow \begin{cases} 2x^2 - 1 = x^2 - x + \dfrac{1}{4} \\ x - \dfrac{1}{2} \ge 0 \end{cases} \Leftrightarrow \begin{cases} x^2 + x - \dfrac{5}{4} = 0 \\ x \ge \dfrac{1}{2} \end{cases} \Leftrightarrow x = \frac{-1 + \sqrt{6}}{2} \quad (\text{thỏa mãn ĐK}).$$

Vậy phương trình (3) có tập nghiệm: $S = \left\{\dfrac{-1 + \sqrt{6}}{2}; \dfrac{2 + 2\sqrt{15}}{7}; \dfrac{2 - 2\sqrt{15}}{7}\right\}.$

*Nhận xét.* Ở thí dụ này ta kết hợp đặt ẩn phụ và tham số hóa làm xuất hiện các hằng đẳng thức: $(A + B + C)^2 = (D + E)^2$.

**Thí dụ 4.** *Giải phương trình:* $\sqrt{2x + 9} = x^2 + 9x + 21 \quad (4).$

**Hướng dẫn giải.** ĐK: $2x + 9 \ge 0 \Leftrightarrow x \ge -\dfrac{9}{2}.$

Đặt $\sqrt{2x + 9} = y \ge 0$, phương trình (4) trở thành:
$$\begin{cases} y^2 = 2x + 9 & (4a) \\ y = x^2 + 9x + 21 & (4b). \end{cases}$$

Nhân phương trình (4b) với $2m$ rồi cộng vào phương trình (4a):
$$y^2 + 2my = 2mx^2 + (18m + 2)x + 42m + 9$$
$$\Leftrightarrow (y + m)^2 = 2mx^2 + 2(9m + 1)x + m^2 + 42m + 9 \quad (4c).$$

Ta chọn $m$ thích hợp để vế phải (4c) là một bình phương, muốn vậy $\Delta'_x = 0$ hay
$$(9m + 1)^2 - 2m(m^2 + 42m + 9) = 0 \Leftrightarrow -2m^3 - 3m^2 + 1 = 0.$$
Ta chọn được $m \in \left\{\dfrac{1}{2}; -1\right\}$.

- Với $m = \dfrac{1}{2}$ thay vào (4c) ta có:
$$\left(y + \frac{1}{2}\right)^2 = x^2 + 11x + \frac{121}{4} \Leftrightarrow \left(y + \frac{1}{2}\right)^2 = \left(x + \frac{11}{2}\right)^2 \Leftrightarrow y + \frac{1}{2} = \pm\left(x + \frac{11}{2}\right)$$
$$\Leftrightarrow y = x + 5 \quad \text{hoặc} \quad y = -x - 6.$$
  - $y = x + 5 \Leftrightarrow \begin{cases} x^2 + 8x + 16 = 0 \\ x \ge \dfrac{-9}{2} \end{cases} \Leftrightarrow x = -4.$
  - $y = -x - 6 \Leftrightarrow \sqrt{2x + 9} = -x - 6 < 0$ với $x \ge \dfrac{-9}{2}$ nên phương trình vô nghiệm.

- Với $m = -1$ thay vào (4c) ta có:
$$(y - 1)^2 = -2x^2 - 16x - 32 \Leftrightarrow (y - 1)^2 + 2(x + 4)^2 = 0 \quad (4d).$$
$\text{VT}(4d) \ge 0$. Dấu "$=$" xảy ra khi $\begin{cases} y - 1 = 0 \\ x + 4 = 0 \end{cases} \Leftrightarrow \begin{cases} \sqrt{2x + 9} - 1 = 0 \\ x = -4 \end{cases} \Leftrightarrow x = -4.$

Vậy phương trình có tập nghiệm: $S = \{-4\}.$

*Nhận xét.* Bằng cách tham số hóa hữu tỷ ta đã có thể giải quyết được các bài toán phương trình, hệ phương trình điển hình như trên. Sau đây chúng ta cùng tìm hiểu một kiểu tham số hóa hữu tỷ khác để giải quyết phương trình dạng đẳng cấp.

## 4. Tham số hóa để giải phương trình dạng đẳng cấp

**Thí dụ 5.** *Giải phương trình sau:* $x^2 + 2x\sqrt{x - \dfrac{1}{x}} = 3x + 1 \quad (5).$

**Lời giải.** ĐK: $\left[\begin{array}{l} -1 \le x < 0 \\ x \ge 1. \end{array}\right.$ Ta có:
$$x^2 + 2x\sqrt{x - \frac{1}{x}} = 3x + 1 \Leftrightarrow (x^2 - 1) + 2x\sqrt{\frac{x^2 - 1}{x}} = 3x.$$

Giả sử tồn tại $m$ không âm thỏa mãn $x^2 - 1 = mx$, khi đó phương trình trở thành:
$$mx + 2x\sqrt{\frac{mx}{x}} = 3x \Leftrightarrow mx + 2x\sqrt{m} = 3x \Leftrightarrow x(m + 2\sqrt{m} - 3) = 0$$
$$\Leftrightarrow m + 2\sqrt{m} - 3 = 0 \quad (\text{do } x \ne 0)$$
$$\Leftrightarrow (\sqrt{m} - 1)(\sqrt{m} + 3) = 0 \Leftrightarrow \sqrt{m} - 1 = 0 \quad (\text{do } \sqrt{m} + 3 > 0) \Leftrightarrow \sqrt{m} = 1 \Leftrightarrow m = 1.$$

Với $m = 1$ ta được phương trình: $x^2 - 1 = x \Leftrightarrow x^2 - x - 1 = 0 \Leftrightarrow x = \dfrac{1 - \sqrt{5}}{2}$ (thỏa mãn ĐK) hoặc $x = \dfrac{1 + \sqrt{5}}{2}$ (thỏa mãn ĐK).

Vậy phương trình (5) có tập nghiệm: $S = \left\{\dfrac{1 \pm \sqrt{5}}{2}\right\}.$

**Thí dụ 6.** *Giải phương trình:* $x^2 + \sqrt[3]{x^4 - x^2} = 2x + 1 \quad (6).$

**Phân tích.** Ta có:
$$x^2 + \sqrt[3]{x^4 - x^2} = 2x + 1 \Leftrightarrow x^2 - 1 + \sqrt[3]{x^2(x^2 - 1)} = 2x.$$

Giả sử tồn tại $m$ thỏa mãn: $x^2 - 1 = mx$, khi đó phương trình trở thành:
$$mx + \sqrt[3]{x^2 \cdot mx} = 2x \Leftrightarrow x(m + \sqrt[3]{m} - 2) = 0 \Leftrightarrow \left[\begin{array}{l} x = 0 \\ m + \sqrt[3]{m} - 2 = 0. \end{array}\right.$$

- Nếu $x = 0$, phương trình (6) trở thành: $0 = 1$ (vô lí).
- Nếu $m + \sqrt[3]{m} - 2 = 0 \Leftrightarrow (\sqrt[3]{m} - 1)(\sqrt[3]{m^2} + \sqrt[3]{m} + 2) = 0$
$$\Leftrightarrow \left[\begin{array}{l} \sqrt[3]{m} - 1 = 0 \\ \sqrt[3]{m^2} + \sqrt[3]{m} + 2 = 0 \end{array}\right. \Leftrightarrow \left[\begin{array}{l} m = 1 \\ \underbrace{\left(\sqrt[3]{m} + \dfrac{1}{2}\right)^2 + \dfrac{7}{4}}_{> 0} = 0 \end{array}\right. \Leftrightarrow m = 1.$$

Với $m = 1$ ta được phương trình: $x^2 - 1 = x \Leftrightarrow x^2 - x - 1 = 0 \Leftrightarrow x = \dfrac{1 \pm \sqrt{5}}{2}.$

Vậy PT (6) có tập nghiệm: $S = \left\{\dfrac{1 \pm \sqrt{5}}{2}\right\}.$

*Nhận xét.* Ở cả hai thí dụ về giải phương trình vô tỷ trên ta đều dựa vào các biểu thức có sẵn trong bài toán kết hợp tham số hóa hữu tỷ để tạo ra nhân tử chung, từ đó có thể dễ dàng chọn $m$.

## 5. Tham số hóa để giải phương trình dạng $f(x) \cdot g(x) = h(x)$

Nếu tồn tại hai số $m, n$ sao cho $m \cdot n \ne 0$ và $h(x) = m[f(x)]^2 + n[g(x)]^2 \Rightarrow f(x) \cdot g(x) = m[f(x)]^2 + n[g(x)]^2$, ta sẽ đưa được phương trình đã cho về phương trình đẳng cấp cơ bản. Ta cùng xét một số phương trình vô tỷ sau:

**Thí dụ 7.** *Giải phương trình:* $\sqrt{2x^3 - 3x^2 + 5x - 2} = x^2 - 5x + 4.$

**Phân tích.** Nếu thực hiện bình phương hai vế ta sẽ khiến bài toán trở nên cồng kềnh, phức tạp hơn nên có thể tìm cách đưa phương trình trên về dạng đẳng cấp như sau:

ĐK: $2x^3 - 3x^2 + 5x - 2 \ge 0 \Leftrightarrow (2x - 1)(x^2 - x + 2) \ge 0 \Leftrightarrow 2x - 1 \ge 0 \Leftrightarrow x \ge \dfrac{1}{2}$ (do $x^2 - x + 2 = \left(x - \dfrac{1}{2}\right)^2 + \dfrac{7}{4} > 0\;\forall x$).

Khi đó: $\sqrt{2x^3 - 3x^2 + 5x - 2} = x^2 - 5x + 4 \Leftrightarrow \sqrt{(2x - 1)(x^2 - x + 2)} = x^2 - 5x + 4.$

Đặt: $\begin{cases} f(x) = \sqrt{2x - 1} \\ g(x) = \sqrt{x^2 - x + 2} \end{cases}$ ($f(x) \ge 0, g(x) > 0$), ta có: $f(x) \cdot g(x) = x^2 - 5x + 4 \quad (7).$

Vấn đề còn lại có tồn tại $m, n$ để $x^2 - 5x + 4 = m[f(x)]^2 + n[g(x)]^2$ hay không? Ta tìm hệ số $m, n$ để:
$$x^2 - 5x + 4 = m[f(x)]^2 + n[g(x)]^2 \Leftrightarrow m(2x - 1) + n(x^2 - x + 2) = x^2 - 5x + 4$$
$$\Leftrightarrow nx^2 + (2m - n)x - m + 2n = x^2 - 5x + 4 \Leftrightarrow n = 1, m = -2.$$

Khi đó phương trình (7) trở thành:
$$f(x) \cdot g(x) = -2[f(x)]^2 + [g(x)]^2.$$

Vì $g(x) > 0$ nên chia hai vế phương trình cho $[g(x)]^2$ ta được:
$$2t^2 + t - 1 = 0 \quad \text{với } t = \frac{f(x)}{g(x)} \ge 0 \Leftrightarrow t = \frac{1}{2} \text{ (thỏa mãn)} \quad \text{hoặc} \quad t = -1 < 0 \text{ (loại)}.$$

Với $t = \dfrac{1}{2} \Rightarrow g(x) = 2f(x) \Leftrightarrow \sqrt{x^2 - x + 2} = 2\sqrt{2x - 1} \Leftrightarrow x^2 - x + 2 = 8x - 4 \Leftrightarrow x^2 - 9x + 6 = 0 \Leftrightarrow x = \dfrac{9 \pm \sqrt{57}}{2}.$

Vì $x \ge \dfrac{1}{2}$ nên $x = \dfrac{9 \pm \sqrt{57}}{2}$ thỏa mãn.

**Thí dụ 8.** *Giải phương trình:* $3\sqrt{x(x + 1)(x - 2)} = 2x^2 - 6x - 2$ với $x > 2$.

**Phân tích.** Với $x > 2$ thì $\sqrt{x(x + 1)(x - 2)}$, $\sqrt{x}$, $\sqrt{x + 1}$, $\sqrt{x - 2}$ luôn xác định.

Đặt $f(x) \cdot g(x) = \sqrt{x(x + 1)(x - 2)}$. Khi đó $f(x) = \sqrt{x(x + 1)}$ hoặc $f(x) = \sqrt{x(x - 2)}$ hoặc $f(x) = \sqrt{(x + 1)(x - 2)}$.

Ta tìm hệ số $m, n$ để: $2x^2 - 6x - 2 = m[f(x)]^2 + n[g(x)]^2$.

Dễ thấy:
$$-2 = m[f(0)]^2 + n[g(0)]^2; \qquad 6 = m[f(-1)]^2 + n[g(-1)]^2; \qquad -6 = m[f(2)]^2 + n[g(2)]^2.$$

- Nếu $f(x) = \sqrt{x(x + 1)} \Rightarrow f(0) = f(-1) = 0 \Rightarrow \begin{cases} -2 = n[g(0)]^2 \\ 6 = n[g(-1)]^2 \end{cases} \Rightarrow \begin{cases} n < 0 \\ n > 0 \end{cases}$: không tồn tại $n$.
- Nếu $f(x) = \sqrt{(x + 1)(x - 2)} \Rightarrow f(-1) = f(2) = 0 \Rightarrow \begin{cases} -6 = n[g(2)]^2 \\ 6 = n[g(-1)]^2 \end{cases} \Rightarrow \begin{cases} n < 0 \\ n > 0 \end{cases}$: không tồn tại $n$.

Vậy ta chọn đặt: $f(x) = \sqrt{x(x - 2)} > 0$, $g(x) = \sqrt{x + 1} > 0$, và xét xem liệu có tồn tại $m, n$ để $2x^2 - 6x - 2 = m[f(x)]^2 + n[g(x)]^2$ không? Ta tìm hệ số $m, n$ để:
$$2x^2 - 6x - 2 = mx(x - 2) + n(x + 1) \Leftrightarrow 2x^2 - 6x - 2 = mx^2 + (-2m + n)x + n \Leftrightarrow n = -2, m = 2.$$

**Ta có thể giải bài toán như sau:** Ta có:
$$3\sqrt{x(x + 1)(x - 2)} = 2x^2 - 6x - 2 \Leftrightarrow 3\sqrt{(x^2 - 2x)(x + 1)} = 2(x^2 - 2x) - 2(x + 1).$$

Đặt $f(x) = \sqrt{x^2 - 2x} > 0$, $g(x) = \sqrt{x + 1} > 0$, ta có: $3f(x) \cdot g(x) = 2[f(x)]^2 - 2[g(x)]^2$.

Chia $2$ vế phương trình cho $[g(x)]^2$ ta được:
$$2t^2 - 3t - 2 = 0 \quad \text{với } t = \frac{f(x)}{g(x)} > 0 \Leftrightarrow t = 2 \text{ (thỏa mãn)} \quad \text{hoặc} \quad t = \frac{-1}{2} < 0 \text{ (loại)}.$$

Với $t = 2 \Rightarrow f(x) = 2g(x) \Leftrightarrow \sqrt{x^2 - 2x} = 2\sqrt{x + 1} \Leftrightarrow x^2 - 2x = 4(x + 1) \Leftrightarrow x^2 - 6x - 4 = 0 \Leftrightarrow x = 3 \pm \sqrt{13}$. Do $x > 2$ nên phương trình có nghiệm $x = 3 + \sqrt{13}$.

*Nhận xét.* Phương trình, hệ phương trình là chủ đề rất rộng được các em học sinh yêu thích, có rất nhiều phương pháp giải khác nhau cho mỗi bài. Việc giải toán cũng cần linh hoạt trong việc kết hợp các phương pháp. Trong bài viết này tác giả chỉ giới thiệu thêm một phương pháp tham số hóa hữu tỷ để giải quyết một số dạng phương trình, hệ phương trình điển hình. Sau đây là một số bài mời bạn đọc tham khảo thêm:

## Bài tập áp dụng

**I. Giải các phương trình sau:**
1. $x^4 + 4x^3 + 3x^2 + 2x - 1 = 0.$
2. $x^4 + 2x^3 - 2x^2 + 6x - 15 = 0.$
3. $32x^4 - 48x^3 - 10x^2 + 21x + 5 = 0.$
4. $x^2 - 1 = 2x\sqrt{x^2 - 2x}.$
5. $x^2 + 4x = (x + 2)\sqrt{x^2 - 2x + 4}.$
6. $\sqrt{3x + 1} = -4x^2 + 13x - 5.$
7. $4\sqrt{x + 1} - 1 = 3x + 2\sqrt{1 - x} + \sqrt{1 - x^2}.$
8. $\sqrt{2x + 4} + 4\sqrt{2 - x} = \sqrt{9x^2 - 16}.$
9. $(4x - 1)\sqrt{x^3 + 1} = 2x^3 + 2x + 1.$
10. $2\sqrt{(x^2 + 5x + 4)(x^2 + 5x + 6)} = 2x^2 + 8x + 9$ với $x \ge 0$.
11. $\sqrt{3}(-x^2 + 3x - 1) = \sqrt{x^4 + x^2 + 1}.$

**II. Giải hệ phương trình:**
$$\begin{cases} y^3 + xy^2 - 2y^2 + x + y - 1 = 0 \\ (y^2 + 1)(x + y)^2 = 1. \end{cases}$$
