---
layout: thtt_article
title: "Ứng dụng của một bất đẳng thức cơ bản"
slug: 02-ung-dung-cua-mot-bat-dang-thuc-co-ban
section: "Dành cho Trung học Cơ sở"
author: "Mai Văn Năm (GV THCS Khánh Hồng, Yên Khánh, Ninh Bình)"
issue: 495
month: "09"
year: 2018
magazine_pages: "4–5, 34"
pages: [6, 7, 36]
lang: vi
permalink: /thtt/495/02-ung-dung-cua-mot-bat-dang-thuc-co-ban/
---

Một số bài toán nếu nhìn thoáng qua ta thấy nó rất bình thường, nhưng bên trong lại mang một vẻ đẹp tiềm ẩn với rất nhiều điều thú vị đang chờ chúng ta khám phá. Chúng ta hãy bắt đầu với bài toán đơn giản sau đây.

**Bài toán.** *Cho $x, y, z$ là các số không âm. Chứng minh rằng: $(x+y)(y+z)(z+x) \ge 8xyz$. (*)*

**Lời giải.** Bài toán này có nhiều cách chứng minh, nhưng cách đơn giản nhất như sau:

Ta có $(\sqrt{x}-\sqrt{y})^2 \ge 0 \Leftrightarrow x + y \ge 2\sqrt{xy}$. Đẳng thức xảy ra khi $x = y$. Tương tự có $y + z \ge 2\sqrt{yz};\ z + x \ge 2\sqrt{zx}$. Nhân các bất đẳng thức trên theo vế ta được

$$(x+y)(y+z)(z+x) \ge 8xyz. \quad (\text{đpcm})$$

## 1. Xây dựng các bài toán khác từ bài toán gốc

Sau đây ta đi xây dựng các bất đẳng thức mới từ bất đẳng thức (*). Từ (*) khai triển vế trái ta được

$$x^2y + x^2z + y^2x + y^2z + z^2x + z^2y + 2xyz \ge 8xyz.$$

Rút gọn, chia hai vế cho $xyz$ ta được:

$$\frac{x+y}{z} + \frac{y+z}{x} + \frac{z+x}{y} \ge 6 \Leftrightarrow \left(\frac{x+y}{z}-1\right) + \left(\frac{y+z}{x}-1\right) + \left(\frac{z+x}{y}-1\right) \ge 3 \Leftrightarrow \frac{x+y-z}{z} + \frac{y+z-x}{x} + \frac{z+x-y}{y} \ge 3.$$

Đặt $y + z - x = a;\ z + x - y = b;\ x + y - z = c \Rightarrow x + y + z = a + b + c \Rightarrow x = \dfrac{b+c}{2};\ y = \dfrac{c+a}{2};\ z = \dfrac{a+b}{2}$. Thay vào ta được $\dfrac{2a}{b+c} + \dfrac{2b}{c+a} + \dfrac{2c}{a+b} \ge 3$. Từ đó có bài toán sau:

**Bài toán 1** *(Bất đẳng thức Nesbit)*. *Cho $a, b, c$ là các số dương. Chứng minh rằng:*

$$\frac{a}{b+c} + \frac{b}{c+a} + \frac{c}{a+b} \ge \frac{3}{2}. \quad (1)$$

Từ (*) chia hai vế cho tích $xyz$ ta được $\dfrac{(x+y)(y+z)(z+x)}{xyz} \ge 8 \Leftrightarrow \left(1+\dfrac{y}{x}\right)\left(1+\dfrac{z}{y}\right)\left(1+\dfrac{x}{z}\right) \ge 8$. Đặt $a = \dfrac{z}{y};\ b = \dfrac{x}{z};\ c = \dfrac{y}{x} \Rightarrow abc = 1$. Ta có bài toán:

**Bài toán 2.** *Cho $a, b, c$ là các số thực dương thỏa mãn $abc = 1$. Chứng minh rằng:*

$$(1+a)(1+b)(1+c) \ge 8. \quad (2)$$

Từ (*) chia hai vế cho tích $xyz$ và biến đổi theo hướng khác ta được $\dfrac{x+y}{z} \cdot \dfrac{y+z}{x} \cdot \dfrac{z+x}{y} \ge 8$. Đặt $a = \dfrac{y+z}{x};\ b = \dfrac{x+z}{y};\ c = \dfrac{y+x}{z}$ thì $a + 1 = \dfrac{x+y+z}{x};\ b + 1 = \dfrac{x+y+z}{y};\ c + 1 = \dfrac{x+y+z}{z}$. Ta có bài toán sau:

**Bài toán 3.** *Cho $a, b, c$ là các số thực dương thỏa mãn $\dfrac{1}{a+1} + \dfrac{1}{b+1} + \dfrac{1}{c+1} = 1$. Chứng minh rằng: $abc \ge 8$. (3)*

Từ (*) nếu đặt $a = y+z;\ b = x+z;\ c = x+y \Rightarrow x+y+z = \dfrac{a+b+c}{2}$ thế thì ta được $x = \dfrac{b+c-a}{2} > 0;\ y = \dfrac{a+c-b}{2} > 0;\ z = \dfrac{a+b-c}{2} > 0$. Từ đó ta có bài toán sau:

**Bài toán 4.** *Với $a, b, c$ là độ dài ba cạnh của một tam giác. Chứng minh rằng:*

$$(a+b-c)(b+c-a)(c+a-b) \le abc. \quad (4)$$

Từ (*) nếu thêm giả thiết $x + y + z = 1$ thay vào ta có $(1-x)(1-y)(1-z) \ge 8xyz \Leftrightarrow 1 - (x+y+z) + (xy+yz+zx) - xyz \ge 8xyz$. Từ đó ta có bài toán sau:

**Bài toán 5.** *Cho $a, b, c$ là các số thực dương thỏa mãn $a + b + c = 1$. Chứng minh rằng:*

$$ab + bc + ca \ge 9abc. \quad (5)$$

Từ (4) chia cả hai vế cho tích $abc$ ta được $\dfrac{(a+b-c)(b+c-a)(c+a-b)}{abc} \le 1 \Leftrightarrow \left(\dfrac{a}{c}+\dfrac{b}{c}-1\right)\left(\dfrac{b}{a}+\dfrac{c}{a}-1\right)\left(\dfrac{c}{b}+\dfrac{a}{b}-1\right) \le 1$. Nếu đặt $x = \dfrac{b}{c};\ y = \dfrac{c}{a};\ z = \dfrac{a}{b} \Rightarrow xyz = 1$ thì ta có:

**Bài toán 6** *(IMO – 2000)*. *Cho các số $x, y, z > 0$ thỏa mãn $xyz = 1$. Chứng minh rằng:*

$$\left(x + \frac{1}{y} - 1\right)\left(y + \frac{1}{z} - 1\right)\left(z + \frac{1}{x} - 1\right) \le 1. \quad (6)$$

Từ (4) nếu thêm giả thiết $a + b + c = 1$ thay vào ta được $(1-2c)(1-2a)(1-2b) \le abc \Leftrightarrow 1 - 2(a+b+c) + 4(ab+bc+ca) - 8abc \le abc$. Từ đó ta có bài toán sau:

**Bài toán 7.** *Cho $x, y, z$ là các số dương thỏa mãn $x + y + z = 1$. Chứng minh rằng:*

$$4(xy + yz + zx) - 9xyz \le 1. \quad (7)$$

Biến đổi tiếp ta có $4(xy+yz+zx) - 9xyz \le 1 \Leftrightarrow 4(xy+yz+zx-2xyz) \le 1 + xyz$. Áp dụng BĐT Cauchy ta có $xyz \le \left(\dfrac{x+y+z}{3}\right)^3 = \dfrac{1}{27}$. Từ đó ta có:

**Bài toán 8** *(IMO – 1984)*. *Cho $x, y, z$ là các số dương thỏa mãn $x + y + z = 1$. Chứng minh rằng:*

$$xy + yz + zx - 2xyz \le \frac{7}{27}. \quad (8)$$

Từ (7) với chú ý rằng $(x+y+z)^2 = x^2 + y^2 + z^2 + 2(xy+yz+zx)$ thì ta có bài toán sau:

**Bài toán 9.** *Cho $x, y, z$ là các số dương thỏa mãn $x + y + z = 1$. Chứng minh rằng:*

$$2(x^2 + y^2 + z^2) + 9xyz \ge 1. \quad (9)$$

*(Đề tuyển sinh vào lớp 10 chuyên Hùng Vương, Phú Thọ, năm học 2017 – 2018).*

Từ (9) tiếp tục thay giả thiết $x + y + z = 1$ và biến đổi ta được

$$2(x^2+y^2+z^2)(x+y+z) + 9xyz \ge 1 \Leftrightarrow 2(x^3+y^3+z^3 + x^2y+x^2z+y^2x+y^2z+z^2x+z^2y) + 9xyz \ge 1.$$

Sử dụng kết quả $x^2y+x^2z+y^2x+y^2z+z^2x+z^2y \le x^3+y^3+z^3+3xyz$ (được suy ra khi khai triển (4)) ta có $2(x^3+y^3+z^3 + x^3+y^3+z^3+3xyz) + 9xyz \ge 1$. Từ đó ta có bài toán sau:

**Bài toán 10.** *Cho $x, y, z$ là các số dương thỏa mãn $x + y + z = 1$. Chứng minh rằng:*

$$x^3 + y^3 + z^3 + \frac{15}{4}xyz \ge \frac{1}{4}. \quad (10)$$

## 2. Ứng dụng để giải các bài toán bất đẳng thức lượng giác

Dưới đây ta sẽ xét một số bài toán bất đẳng thức lượng giác được giải bằng phương pháp đại số nhờ áp dụng BĐT (*).

**Bài toán 11.** *Cho tam giác $ABC$ nhọn. Chứng minh rằng: $\cos A \cos B \cos C \le \dfrac{1}{8}$. (11)*

**Lời giải.** Áp dụng định lí côsin cho $\triangle ABC$ ta có

$$(11) \Leftrightarrow \frac{b^2+c^2-a^2}{2bc} \cdot \frac{c^2+a^2-b^2}{2ca} \cdot \frac{a^2+b^2-c^2}{2ab} \le \frac{1}{8} \Leftrightarrow 2c^2 \cdot 2a^2 \cdot 2b^2 \ge 8(b^2+c^2-a^2)(c^2+a^2-b^2)(a^2+b^2-c^2).$$

Đặt $x = b^2+c^2-a^2;\ y = c^2+a^2-b^2;\ z = a^2+b^2-c^2$ với $x, y, z > 0$ suy ra $2a^2 = y+z;\ 2b^2 = z+x;\ 2c^2 = x+y$, bất đẳng thức có dạng $(x+y)(y+z)(z+x) \ge 8xyz$ (*).

**Bài toán 12.** *Chứng minh rằng trong tam giác $ABC$ luôn có: $\cos^2 A + \cos^2 B + \cos^2 C \ge \dfrac{3}{4}$. (12)*

**Lời giải.** Áp dụng định lí hàm số côsin cho $\triangle ABC$ ta thấy BĐT (12) tương đương với

$$4\left[\left(\frac{b^2+c^2-a^2}{2bc}\right)^2 + \left(\frac{c^2+a^2-b^2}{2ca}\right)^2 + \left(\frac{a^2+b^2-c^2}{2ab}\right)^2\right] \ge 3$$

$$\Leftrightarrow a^2(b^2+c^2-a^2)^2 + b^2(c^2+a^2-b^2)^2 + c^2(a^2+b^2-c^2)^2 \ge 3a^2b^2c^2.$$

Đặt $x = b^2+c^2-a^2;\ y = c^2+a^2-b^2;\ z = a^2+b^2-c^2$ (với $\triangle ABC$ nhọn thì $x, y, z > 0$) suy ra $a^2 = \dfrac{y+z}{2};\ b^2 = \dfrac{z+x}{2};\ c^2 = \dfrac{x+y}{2}$. Khi đó bất đẳng thức được đưa về:

$$\frac{y+z}{2}x^2 + \frac{z+x}{2}y^2 + \frac{x+y}{2}z^2 \ge 3\frac{x+y}{2}\frac{y+z}{2}\frac{z+x}{2} \Leftrightarrow x^2y + x^2z + y^2x + y^2z + z^2x + z^2y \ge 6xyz \Leftrightarrow (x+y)(y+z)(z+x) \ge 8xyz. \quad (*)$$

**Bài toán 13.** *Chứng minh rằng trong tam giác $ABC$ nhọn luôn có: $\cos A + \cos B + \cos C \le \dfrac{3}{2}$. (13)*

**Lời giải.** Áp dụng định lí hàm số côsin cho $\triangle ABC$ ta thấy BĐT (13) tương đương với

$$\frac{b^2+c^2-a^2}{2bc} + \frac{c^2+a^2-b^2}{2ca} + \frac{a^2+b^2-c^2}{2ab} \le \frac{3}{2} \Leftrightarrow a(b^2+c^2-a^2) + b(c^2+a^2-b^2) + c(a^2+b^2-c^2) \le 3abc$$

$$\Leftrightarrow a^2b + a^2c + b^2a + b^2c + c^2a + c^2b \le a^3 + b^3 + c^3 + 3abc \Leftrightarrow (a+b-c)(b+c-a)(c+a-b) \le abc.$$

Đặt $a+b-c = z;\ b+c-a = x;\ c+a-b = y$ thì $a = \dfrac{y+z}{2};\ b = \dfrac{z+x}{2};\ c = \dfrac{x+y}{2}$, bất đẳng thức có dạng $(x+y)(y+z)(z+x) \ge 8xyz$.

**Bài toán 14.** *Chứng minh rằng trong tam giác $ABC$ ta luôn có: $\sin\dfrac{A}{2}\sin\dfrac{B}{2}\sin\dfrac{C}{2} \le \dfrac{1}{8}$. (14)*

**Lời giải.** Ta có

$$2\sin^2\frac{A}{2} = 1 - \cos A = 1 - \frac{b^2+c^2-a^2}{2bc} = \frac{a^2-(b-c)^2}{2bc} \Rightarrow \sin\frac{A}{2} = \frac{1}{2}\sqrt{\frac{(a+b-c)(a+c-b)}{bc}};$$

tương tự $\sin\dfrac{B}{2} = \dfrac{1}{2}\sqrt{\dfrac{(b+a-c)(b+c-a)}{ca}};\ \sin\dfrac{C}{2} = \dfrac{1}{2}\sqrt{\dfrac{(c+b-a)(c+a-b)}{ab}}$.

Thay vào ta thấy BĐT (14) tương đương với $(a+b-c)(b+c-a)(c+a-b) \le abc$ (luôn đúng theo (4)).

Như vậy từ một bài toán đơn giản nhưng ta có thể sáng tạo ra các bài toán từng xuất hiện trong các kì thi chọn học sinh giỏi và thi Olympic Toán Quốc tế (IMO), qua đó ta thấy rằng mọi bài toán khó đều trở nên đơn giản nếu ta biết cách đơn giản hóa vấn đề.
