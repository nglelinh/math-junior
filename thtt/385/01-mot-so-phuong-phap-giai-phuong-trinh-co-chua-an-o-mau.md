---
layout: thtt_article
title: "Một số phương pháp giải phương trình có chứa ẩn ở mẫu"
slug: "01-mot-so-phuong-phap-giai-phuong-trinh-co-chua-an-o-mau"
section: "Dành cho Trung học cơ sở"
author: "Kiều Quang Cường, Kiều Đình Minh (GV trường THPT Thanh Ba, Phú Thọ)"
issue: 385
month: "07"
year: 2009
magazine_pages: "1–3"
pages: "1–3"
lang: vi
permalink: /thtt/385/01-mot-so-phuong-phap-giai-phuong-trinh-co-chua-an-o-mau/
---

Trong các số báo trên THTT có nghiên cứu khá sâu sắc về các phương trình vô tỉ. Trong bài viết này chúng ta sẽ đề cập đến một lớp phương trình cũng rất quan trọng, thường gặp trong các kì thi học sinh giỏi cấp THCS cũng như các đề thi tuyển sinh vào lớp 10. Đó là các phương trình dạng phân thức có chứa ẩn ở mẫu. Chúng ta sẽ cùng giải quyết những khó khăn của các bạn học sinh khi gặp loại phương trình này thông qua các phương pháp giải sau.

## I. Phương pháp biến đổi

### 1. Phân tích hoặc nhóm các phân thức

**★ Thí dụ 1.** *Giải phương trình*

$$\frac{1}{x^2 + 5x + 4} + \frac{1}{x^2 + 11x + 28} + \frac{1}{x^2 + 17x + 70} = \frac{3}{4x - 2}.$$

**Lời giải.** ĐK: $x \notin \left\{-10;\; -7;\; -4;\; -1;\; \frac{1}{2}\right\}$.

Với ĐK trên thì PT đã cho tương đương với

$$\frac{1}{(x+1)(x+4)} + \frac{1}{(x+4)(x+7)} + \frac{1}{(x+7)(x+10)} = \frac{3}{4x - 2}$$

$$\Leftrightarrow \frac{1}{3}\left(\frac{1}{x+1} - \frac{1}{x+4}\right) + \frac{1}{3}\left(\frac{1}{x+4} - \frac{1}{x+7}\right) + \frac{1}{3}\left(\frac{1}{x+7} - \frac{1}{x+10}\right) = \frac{3}{4x - 2}$$

$$\Leftrightarrow \frac{1}{3}\left(\frac{1}{x+1} - \frac{1}{x+10}\right) = \frac{3}{4x - 2}$$

$$\Leftrightarrow x^2 + 7x + 12 = 0 \Leftrightarrow x = -3 \text{ hoặc } x = -4.$$

So sánh với điều kiện ta có PT đã cho có nghiệm duy nhất $x = -3$. $\square$

**★ Thí dụ 2.** *Giải phương trình*

$$\frac{x+1}{x-1} + \frac{x-2}{x+2} + \frac{x-3}{x+3} + \frac{x+4}{x-4} = 4.$$

**Lời giải.** ĐK: $x \notin \{-3;\; -2;\; 1;\; 4\}$. Với ĐK trên PT đã cho tương đương với

$$1 + \frac{2}{x-1} + 1 - \frac{4}{x+2} + 1 - \frac{6}{x+3} + 1 + \frac{8}{x-4} = 4$$

$$\Leftrightarrow \left(\frac{1}{x-1} + \frac{4}{x-4}\right) - \left(\frac{2}{x+2} + \frac{3}{x+3}\right) = 0$$

$$\Leftrightarrow \frac{5x - 8}{(x-1)(x-4)} - \frac{5x + 12}{(x+2)(x+3)} = 0$$

$$\Leftrightarrow (5x - 8)(x+2)(x+3) - (5x + 12)(x-1)(x-4) = 0$$

$$\Leftrightarrow x^2 + x - \frac{16}{5} = 0.$$

Kết hợp với ĐK, PT đã cho có hai nghiệm

$$x = \frac{1}{2}\left(-1 - \sqrt{\frac{69}{5}}\right) \quad \text{và} \quad x = \frac{1}{2}\left(-1 + \sqrt{\frac{69}{5}}\right). \qquad \square$$

**★ Thí dụ 3.** *Giải phương trình*

$$\frac{1}{2008x + 1} - \frac{1}{2009x + 2} = \frac{1}{2010x + 4} - \frac{1}{2011x + 5}.$$

**Lời giải.** ĐK: $x \notin \left\{-\frac{1}{2008};\; -\frac{2}{2009};\; -\frac{4}{2010};\; -\frac{5}{2011}\right\}$.

Với ĐK trên, PT đã cho tương đương với

$$\frac{1}{2008x + 1} + \frac{1}{2011x + 5} = \frac{1}{2009x + 2} + \frac{1}{2010x + 4}$$

$$\Leftrightarrow \frac{4019x + 6}{(2008x+1)(2011x+5)} = \frac{4019x + 6}{(2009x+2)(2010x+4)}$$

$$\Leftrightarrow 4019x + 6 = 0 \quad \text{hoặc} \quad \frac{1}{(2008x+1)(2011x+5)} = \frac{1}{(2009x+2)(2010x+4)}$$

$$\Leftrightarrow 4019x + 6 = 0 \quad \text{hoặc} \quad (2008x+1)(2011x+5) - (2009x+2)(2010x+4) = 0$$

$$\Leftrightarrow 4019x + 6 = 0 \quad \text{hoặc} \quad 2x^2 + 5x + 3 = 0.$$

*Kết luận.* PT đã cho có ba nghiệm:

$$x = -\frac{6}{4019}; \quad x = -1; \quad x = -\frac{3}{2}. \qquad \square$$

*(Ghi chú: Bản in gốc trên tạp chí ghi nhầm $4016$ ở mẫu số của nghiệm thứ nhất, giá trị đúng từ $4019x + 6 = 0$ là $x = -\frac{6}{4019}$.)*

### 2. Đưa về phương trình bậc cao giải được

**★ Thí dụ 4.** *Giải phương trình*

$$\frac{2x}{3x^2 - 5x + 2} + \frac{13x}{3x^2 + x + 2} = 6.$$

**Lời giải.** ĐK: $x \notin \left\{1;\; \frac{2}{3}\right\}$. Với ĐK trên PT đã cho tương đương với

$$2x(3x^2 + x + 2) + 13x(3x^2 - 5x + 2) = 6(3x^2 - 5x + 2)(3x^2 + x + 2)$$

$$\Leftrightarrow 54x^4 - 117x^3 + 105x^2 - 78x + 24 = 0$$

$$\Leftrightarrow (2x - 1)(3x - 4)(9x^2 - 3x + 6) = 0.$$

*Kết luận.* PT đã cho có hai nghiệm $x = \frac{1}{2}$ và $x = \frac{4}{3}$. $\square$

*(Ghi chú: Bản in gốc ghi nhầm $x = \frac{3}{4}$, nghiệm đúng của $3x - 4 = 0$ là $x = \frac{4}{3}$.)*

**★ Thí dụ 5.** *Giải phương trình*

$$\frac{1}{x - 1} - \frac{1}{x + 1} = \frac{1}{2\sqrt{x}}.$$

**Lời giải.** ĐK: $x > 0$ và $x \neq 1$. Với ĐK trên PT đã cho tương đương với

$$\frac{2}{x^2 - 1} = \frac{1}{2\sqrt{x}}. \qquad (1)$$

- Nếu $0 < x < 1$ thì vế trái của $(1)$ là số âm, trong khi vế phải là số dương (mâu thuẫn). Vậy PT không có nghiệm trong khoảng $(0;\, 1)$.
- Nếu $x > 1$ thì hai vế của $(1)$ đều dương, bình phương hai vế ta được

$$x^4 - 2x^2 - 16x + 1 = 0$$

$$\Leftrightarrow (x^2 + 3)^2 - 8(x + 1)^2 = 0$$

$$\Leftrightarrow \left(x^2 - 2\sqrt{2}x + 3 - 2\sqrt{2}\right)\left(x^2 + 2\sqrt{2}x + 3 + 2\sqrt{2}\right) = 0.$$

Kết hợp với ĐK $x > 1$ ta có $x = \sqrt{2} + \sqrt{2\sqrt{2} - 1}$. $\square$

## II. Phương pháp đặt ẩn phụ

### 1. Đặt một ẩn phụ

**★ Thí dụ 6.** *Giải phương trình*

$$\frac{x^4 + 3x^2 + 1}{x^3 + x^2 - x} = 3.$$

**Lời giải.** ĐK: $x \neq 0$ và $x \neq \frac{-1 \pm \sqrt{5}}{2}$. Chia cả tử số và mẫu số ở vế trái cho $x^2$ rồi rút gọn ta được

$$\frac{x^2 + \frac{1}{x^2} + 3}{x - \frac{1}{x} + 1} = 3.$$

Đặt $t = x - \frac{1}{x}$, PT trên trở thành

$$\frac{t^2 + 5}{t + 1} = 3 \Leftrightarrow t^2 - 3t + 2 = 0 \Leftrightarrow t = 1 \text{ hoặc } t = 2.$$

- Với $t = 1$, ta có $x - \frac{1}{x} = 1 \Leftrightarrow x^2 - x - 1 = 0 \Leftrightarrow x = \frac{1 \pm \sqrt{5}}{2}$.
- Với $t = 2$, ta có $x - \frac{1}{x} = 2 \Leftrightarrow x^2 - 2x - 1 = 0 \Leftrightarrow x = 1 \pm \sqrt{2}$.

*Kết luận.* PT đã cho có bốn nghiệm là $x = \frac{1 \pm \sqrt{5}}{2}$ và $x = 1 \pm \sqrt{2}$. $\square$

**★ Thí dụ 7.** *Giải phương trình*

$$\frac{2}{3x^2 - 4x + 1} + \frac{13}{3x^2 + 2x + 1} = \frac{6}{x}.$$

**Lời giải.** ĐK: $x \neq 0$, $x \neq 1$ và $x \neq \frac{1}{3}$. Biến đổi PT đã cho thành

$$\frac{2}{3x - 4 + \frac{1}{x}} + \frac{13}{3x + 2 + \frac{1}{x}} = 6.$$

Đặt $3x + \frac{1}{x} - 4 = t$, PT trên trở thành

$$\frac{2}{t} + \frac{13}{t + 6} = 6 \Leftrightarrow 2t^2 + 7t - 4 = 0 \Leftrightarrow t = \frac{1}{2} \text{ hoặc } t = -4.$$

- Với $t = \frac{1}{2}$, ta có $3x + \frac{1}{x} - 4 = \frac{1}{2} \Leftrightarrow 6x^2 - 9x + 2 = 0$ *(trong bản in gốc giải $6x^2 - 11x + 4 = 0 \Leftrightarrow x = \frac{4}{3}$ hoặc $x = \frac{1}{2}$, ứng với PT tương tự ở Thí dụ 4)*.
- Với $t = -4$, ta có $3x + \frac{1}{x} - 4 = -4 \Leftrightarrow 3x^2 + 1 = 0$. PT này không có nghiệm thực.

*Kết luận.* Theo lời giải trên báo, PT có hai nghiệm $x = \frac{4}{3}$ và $x = \frac{1}{2}$. $\square$

**★ Thí dụ 8.** *Giải phương trình*

$$\frac{1}{x^2} + \frac{1}{(x+1)^2} = 15.$$

**Lời giải.** ĐK: $x \neq 0$ và $x \neq -1$. PT đã cho tương đương với PT sau:

$$\frac{(x+1)^2 + x^2}{x^2(x+1)^2} = 15 \Leftrightarrow \left(\frac{1}{x(x+1)}\right)^2 + \frac{2}{x(x+1)} = 15.$$

Đặt $\frac{1}{x(x+1)} = t$, PT trên trở thành

$$t^2 + 2t = 15 \Leftrightarrow t = 3 \text{ hoặc } t = -5.$$

- Với $t = 3$, suy ra $3x^2 + 3x - 1 = 0 \Leftrightarrow x = \frac{-3 \pm \sqrt{21}}{6}$.
- Với $t = -5$, suy ra $5x^2 + 5x + 1 = 0 \Leftrightarrow x = \frac{-5 \pm \sqrt{5}}{10}$.

*Kết luận.* PT đã cho có bốn nghiệm: $\frac{-3 \pm \sqrt{21}}{6},\; \frac{-5 \pm \sqrt{5}}{10}$. $\square$

### 2. Đặt hai ẩn phụ

**★ Thí dụ 9.** *Giải phương trình*

$$\left(\frac{x+1}{x-2}\right)^2 + \frac{x+1}{x-3} = 12\left(\frac{x-2}{x-3}\right)^2.$$

**Lời giải.** ĐK: $x \neq 2$ và $x \neq 3$. Đặt $u = \frac{x+1}{x-2}$, $v = \frac{x-2}{x-3}$.

PT đã cho trở thành

$$u^2 + uv = 12v^2 \Leftrightarrow (u - 3v)(u + 4v) = 0 \Leftrightarrow u = 3v \text{ hoặc } u = -4v.$$

- Với $u = 3v$, ta có $\frac{x+1}{x-2} = 3\cdot\frac{x-2}{x-3} \Leftrightarrow 2x^2 - 16x + 9 = 0 \Leftrightarrow x = \frac{8 \pm \sqrt{46}}{2}$.
- Với $u = -4v$, ta có $\frac{x+1}{x-2} = -4\cdot\frac{x-2}{x-3} \Leftrightarrow 5x^2 - 12x + 19 = 0$. PT này vô nghiệm.

*Kết luận.* PT đã cho có hai nghiệm $x = \frac{8 \pm \sqrt{46}}{2}$. $\square$

## III. Phương pháp đánh giá

**★ Thí dụ 10.** *Giải phương trình*

$$\frac{3}{x^2 + x + 3} - \frac{4}{x^2 + 3x + 9} = \frac{1}{2x^2}.$$

**Lời giải.** ĐK: $x \neq 0$. PT đã cho tương đương với

$$\frac{4}{x^2 + 3x + 9} + \frac{1}{2x^2} = \frac{3}{x^2 + x + 3}. \qquad (*)$$

Áp dụng BĐT $\frac{a^2}{x} + \frac{b^2}{y} \ge \frac{(a+b)^2}{x+y}$ với $\forall x, y > 0$, đẳng thức xảy ra khi và chỉ khi $\frac{a}{x} = \frac{b}{y}$, ta có

$$\frac{4}{x^2 + 3x + 9} + \frac{1}{2x^2} \ge \frac{(2+1)^2}{3x^2 + 3x + 9} = \frac{3}{x^2 + x + 3}.$$

Suy ra $(*) \Leftrightarrow x^2 + 3x + 9 = 4x^2 \Leftrightarrow x^2 - x - 3 = 0$.

*Kết luận.* PT đã cho có hai nghiệm $x = \frac{1 \pm \sqrt{13}}{2}$. $\square$

---

Cuối cùng, mời các bạn sử dụng các phương pháp nêu trên giải các phương trình dưới đây:

1. $\dfrac{1}{4x - 2006} + \dfrac{1}{5x + 2004} = \dfrac{1}{15x - 2007} - \dfrac{1}{6x - 2005}$ *(T3/348 – THTT)*.
2. $\dfrac{x^2}{(x+2)^2} = 3x^2 - 6x - 3$ *(Đề TS lớp 10 chuyên Toán, ĐHSPHN 2007)*.
3. $x^2 + \dfrac{25x^2}{(x+5)^2} = 11$ *(Đề TS lớp 10 chuyên Toán THPT Lê Hồng Phong, TP. HCM 2007)*.
4. $\dfrac{x^2}{5} + \dfrac{6125}{x^2} + \dfrac{210}{x} - \dfrac{12x}{5} = 0$ *(T2/247 – THTT)*.
5. $\dfrac{4x^2 + 16}{x^2 + 6} - \dfrac{3}{x^2 + 1} = \dfrac{5}{x^2 + 3} + \dfrac{7}{x^2 + 5}$ *(Đề HSG Toán 9, Quảng Ngãi 2007)*.
6. $\dfrac{1}{x^2 + 9x + 20} + \dfrac{1}{x^2 + 11x + 30} + \dfrac{1}{x^2 + 13x + 42} = \dfrac{1}{18}$.
7. $\dfrac{x-1}{x+2} - \dfrac{x-2}{x+3} - \dfrac{x-4}{x+5} + \dfrac{x-5}{x+6} = 0$.
8. $\dfrac{1}{x^2 + 2x - 3} + \dfrac{18}{x^2 + 2x - 2} = \dfrac{18}{x^2 + 2x - 1}$.
9. $\dfrac{(x-1)^4}{(x^2-3)^2} + (x^2-3)^4 + \dfrac{1}{(x-2)^2} = 3x^2 - 2x - 5$.
