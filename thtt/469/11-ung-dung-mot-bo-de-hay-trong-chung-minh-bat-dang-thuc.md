---
layout: thtt_article
title: "Ứng dụng một bổ đề hay trong chứng minh bất đẳng thức"
slug: 11-ung-dung-mot-bo-de-hay-trong-chung-minh-bat-dang-thuc
section: "Diễn đàn phương pháp giải toán"
author: "Ngô Trung Hiếu (SV K39 SP Toán, ĐH Cần Thơ) & Cao Minh Quang (GV THPT chuyên Nguyễn Bỉnh Khiêm, Vĩnh Long)"
issue: 469
month: "07"
year: 2016
magazine_pages: "28–31"
pages: [30, 31, 32, 33]
lang: vi
permalink: /thtt/469/11-ung-dung-mot-bo-de-hay-trong-chung-minh-bat-dang-thuc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/469/photos/header-dd-ppgt.webp' | relative_url }}" alt="Chuyên mục Diễn đàn phương pháp giải toán">
</figure>

Trong bài viết này, chúng tôi xin nêu một bổ đề khá thú vị và dùng bổ đề này có thể giải được lớp các bài toán bất đẳng thức có liên quan đến các hạng tử dạng Nesbitt $f\left(\dfrac{a}{b + c}, \dfrac{b}{c + a}, \dfrac{c}{a + b}\right)$.

### Bổ đề
Cho các số thực không âm $a, b, c$ thỏa mãn $c = \min\{a, b, c\}$, khi đó ta có bất đẳng thức

$$\sqrt{\frac{a}{b + c}} + \sqrt{\frac{b}{c + a}} \ge 2\sqrt{\frac{a + b}{a + b + 2c}} \quad (*).$$

Bổ đề trên từng được phát biểu trong quyển sách *"Bất đẳng thức và những lời giải hay"* của hai tác giả Võ Quốc Bá Cẩn và Trần Quốc Anh. Sau đây là chứng minh bổ đề.

**Chứng minh.** Vì bất đẳng thức được biểu diễn dưới dạng thuần nhất nên ta có thể chuẩn hóa $a + b + c = 3$. Mặt khác do $c = \min\{a, b, c\}$ nên ta có $a + b \ge 2$. Ta viết lại bổ đề $(*)$ như sau

$$\sqrt{\frac{a}{3 - a}} + \sqrt{\frac{b}{3 - b}} \ge 2\sqrt{\frac{a + b}{6 - (a + b)}}.$$

Đặt $x = \sqrt{\dfrac{a}{3 - a}}$ và $y = \sqrt{\dfrac{b}{3 - b}}$, ta suy ra $a = \dfrac{3x^2}{x^2 + 1}$ và $b = \dfrac{3y^2}{y^2 + 1}$.

Ta có $xy = \sqrt{\dfrac{ab}{(b + c)(a + c)}} \le 1$.

Vì $a + b \ge 2$ nên $\dfrac{3x^2}{x^2 + 1} + \dfrac{3y^2}{y^2 + 1} \ge 2$ hay $x^2 + 4x^2y^2 + y^2 - 2 \ge 0$.

Bất đẳng thức cần chứng minh tương đương với

$$x + y \ge 2\sqrt{\frac{2x^2y^2 + x^2 + y^2}{x^2 + y^2 + 2}} \Leftrightarrow (x^2 + 4xy + y^2 - 2)(x - y)^2 \ge 0.$$

Bất đẳng thức cuối luôn đúng vì $x^2 + 4xy + y^2 - 2 \ge x^2 + 4x^2y^2 + y^2 - 2 \ge 0$.

Bổ đề được chứng minh xong. Đẳng thức xảy ra khi và chỉ khi $a = b$ hoặc $c = 0$.

---

### Bài toán 1 *(Bất đẳng thức Nesbitt)*
Cho $a, b, c$ là các số thực dương. Chứng minh rằng

$$\frac{a}{b + c} + \frac{b}{c + a} + \frac{c}{a + b} \ge \frac{3}{2}.$$

**Lời giải.** Không mất tổng quát, ta giả sử $c = \min\{a, b, c\}$, áp dụng bất đẳng thức Bunyakovsky và bổ đề $(*)$, ta có

$$\frac{a}{b + c} + \frac{b}{c + a} \ge \frac{1}{2}\left(\sqrt{\frac{a}{b + c}} + \sqrt{\frac{b}{c + a}}\right)^2 \ge \frac{2(a + b)}{a + b + 2c}.$$

Đặt $t = \dfrac{c}{a + b}$, ta đưa bài toán về chứng minh:

$$\frac{2}{1 + 2t} + t \ge \frac{3}{2} \Leftrightarrow \frac{(2t - 1)^2}{2t + 1} \ge 0 \quad (\text{hiển nhiên đúng}).$$

Vậy ta có điều cần chứng minh. Đẳng thức xảy ra khi và chỉ khi $a = b = c$.

*Nhận xét.* Bất đẳng thức

$$\frac{a}{b + c} + \frac{b}{c + a} \ge \frac{2(a + b)}{a + b + 2c} \quad (**)$$

được suy ra từ bổ đề $(*)$ nhưng bất đẳng thức hệ quả này lại không bị ràng buộc điều kiện $c = \min\{a, b, c\}$, hệ quả này đúng với mọi số thực không âm $a, b, c$ thỏa mãn điều kiện xác định của các phân số. Cụ thể, hệ quả trên tương đương bất đẳng thức

$$\frac{(a + b + c)(a - b)^2}{(a + c)(b + c)(a + b + 2c)} \ge 0.$$

Đẳng thức xảy ra khi và chỉ khi $a = b$.

---

### Bài toán 2
Cho các số thực không âm $x, y, z$ thỏa mãn điều kiện $xy + yz + zx + 2xyz = 1$. Chứng minh rằng $x + y + 4z \ge 2$.

**Lời giải.** Từ điều kiện $xy + yz + zx + 2xyz = 1$, ta suy ra tồn tại các số thực không âm $a, b, c$ thỏa mãn không có hai số nào đồng thời bằng không sao cho

$$x = \frac{a}{b + c}, \quad y = \frac{b}{c + a}, \quad z = \frac{c}{a + b}.$$

Khi đó bất đẳng thức cần chứng minh được viết lại như sau $\dfrac{a}{b + c} + \dfrac{b}{c + a} + \dfrac{4c}{a + b} \ge 2$.

Áp dụng hệ quả $(**)$, ta có

$$\frac{a}{b + c} + \frac{b}{c + a} + \frac{4c}{a + b} \ge \frac{2(a + b)}{a + b + 2c} + \frac{4c}{a + b} = \frac{2}{1 + t} + 2t, \quad \text{với } t = \frac{2c}{a + b}, \, t \ge 0.$$

Do vậy ta chỉ cần chứng minh $\dfrac{2}{1 + t} + 2t \ge 2 \Leftrightarrow \dfrac{t^2}{t + 1} \ge 0$, hiển nhiên đúng.

Đẳng thức xảy ra khi và chỉ khi $x = y = 1, z = 0$.

---

### Bài toán 3
Cho các số thực không âm $a, b, c$ thỏa mãn $c = \min\{a, b, c\}$. Chứng minh rằng

$$\sqrt{\frac{a}{b + c}} + \sqrt{\frac{b}{c + a}} + \frac{2c}{a + b} \ge 2.$$

**Lời giải.** Vì $c = \min\{a, b, c\}$ nên áp dụng bổ đề $(*)$, ta có

$$\sqrt{\frac{a}{b + c}} + \sqrt{\frac{b}{c + a}} + \frac{2c}{a + b} \ge 2\sqrt{\frac{a + b}{a + b + 2c}} + \frac{2c}{a + b} = \frac{2}{\sqrt{1 + t}} + t,$$

với $t = \dfrac{2c}{a + b}$, $t \in [0, 1]$. Ta cần chứng minh $\dfrac{2}{\sqrt{1 + t}} + t \ge 2, \, t \in [0, 1]$.

Biến đổi tương đương:

$$\frac{2}{\sqrt{1 + t}} \ge 2 - t \Leftrightarrow \frac{4}{1 + t} \ge (2 - t)^2 \Leftrightarrow \frac{t^2(3 - t)}{1 + t} \ge 0.$$

Bất đẳng thức cuối hiển nhiên đúng với mọi $t \in [0, 1]$. Đẳng thức xảy ra khi $a = b, c = 0$.

---

### Bài toán 4 *(Việt Nam 1996)*
Cho $x, y, z$ là các số thực không âm và thỏa mãn điều kiện $xy + yz + zx + xyz = 4$. Chứng minh rằng $x + y + z \ge xy + yz + zx$.

**Lời giải.** Từ điều kiện $xy + yz + zx + xyz = 4$, tồn tại các số thực không âm $a, b, c$ sao cho $x = \dfrac{2a}{b + c}, y = \dfrac{2b}{c + a}, z = \dfrac{2c}{a + b}$.

Không mất tổng quát, giả sử $c = \min\{a, b, c\}$, suy ra $z \le 1$. Ta có

$$xy = \frac{4ab}{(a + c)(b + c)} = \frac{4}{\dfrac{c(a + b + c)}{ab} + 1} \le \frac{4}{\dfrac{4c(a + b + c)}{(a + b)^2} + 1} = \frac{4}{\left(1 + \dfrac{2c}{a + b}\right)^2} = \frac{4}{(1 + z)^2}.$$

Mặt khác, ta có $x + y = 2\left(\dfrac{a}{b + c} + \dfrac{b}{c + a}\right) \ge \dfrac{4(a + b)}{a + b + 2c} = \dfrac{4}{1 + z}$.

Bất đẳng thức ở đề bài viết lại thành $(x + y)(1 - z) + z \ge xy$.

Từ các đánh giá trên, ta đưa về chứng minh bất đẳng thức mạnh hơn là

$$\frac{4}{1 + z}(1 - z) + z \ge \frac{4}{(1 + z)^2} \Leftrightarrow \frac{z(z - 1)^2}{(1 + z)^2} \ge 0 \quad (\text{hiển nhiên đúng}).$$

Đẳng thức xảy ra khi và chỉ khi $(x; y; z) = (1; 1; 1)$ hoặc $(x; y; z) = (2; 2; 0)$ hoặc các hoán vị.

---

### Bài toán 5 *(Bosnia 2008)*
Cho $a, b, c$ là các số thực không âm sao cho không có hai số nào đồng thời bằng $0$. Chứng minh rằng

$$\left(1 + \frac{4a}{b + c}\right)\left(1 + \frac{4b}{c + a}\right)\left(1 + \frac{4c}{a + b}\right) \ge 25 \quad (1).$$

**Lời giải.** Đặt $x = \dfrac{2a}{b + c}, y = \dfrac{2b}{c + a}, z = \dfrac{2c}{a + b}$. Giả sử $c = \min\{a, b, c\}$. Khi đó $x, y, z \ge 0$ và $xy + yz + zx + xyz = 4$. Bất đẳng thức $(1)$ viết lại là:

$$(1 + 2x)(1 + 2y)(1 + 2z) \ge 25 \Leftrightarrow 1 + 2(x + y + z) + 4(xy + yz + zx) + 8xyz \ge 25$$

$$\Leftrightarrow x + y + z + 4 \ge 2(xy + yz + zx) \quad (1.1).$$

- *Trường hợp 1:* $2z \le 1$. Khi đó $(1.1)$ tương đương với $(x + y)(1 - 2z) + z + 4 \ge 2xy$. Theo bài toán 4, $x + y \ge \dfrac{4}{1 + z}$, $xy \le \dfrac{4}{(1 + z)^2}$, nên chỉ cần chứng minh

$$\frac{4(1 - 2z)}{1 + z} + z + 4 \ge \frac{8}{(1 + z)^2} \Leftrightarrow \frac{z(z^2 - 2z + 5)}{(z + 1)^2} \ge 0 \quad (\text{hiển nhiên đúng}).$$

- *Trường hợp 2:* $2z > 1$, khi đó $(1.1)$ viết lại thành $z + 4 \ge 2xy + (x + y)(2z - 1)$ $(1.2)$.

Ta có $x + y = \dfrac{2a}{b + c} + \dfrac{2b}{c + a} \le \dfrac{2a}{2c} + \dfrac{2b}{2c} = \dfrac{a + b}{c} = \dfrac{2}{z}$ và $2xy \le \dfrac{8}{(1 + z)^2}$.

Vậy $(1.2)$ đúng nếu

$$z + 4 \ge \frac{8}{(z + 1)^2} + \frac{2(2z - 1)}{z} \Leftrightarrow \frac{z^4 + 2z^3 + 3z^2 - 4z + 2}{z(1 + z)^2} \ge 0.$$

Điều này đúng vì với $2z > 1$ thì $z^4 + 2z^3 + 3z^2 - 4z + 2 = z^4 + 1 + (2z - 1)(z^2 + 2z - 1) > 0$.

Đẳng thức xảy ra khi và chỉ khi $a = b, c = 0$ hoặc các hoán vị.

---

### Bài toán 6 *(MOSP 2002)*
Cho $a, b, c$ là các số thực dương. Chứng minh rằng

$$\sqrt[3]{\left(\frac{2a}{b + c}\right)^2} + \sqrt[3]{\left(\frac{2b}{c + a}\right)^2} + \sqrt[3]{\left(\frac{2c}{a + b}\right)^2} \ge 3.$$

**Lời giải.** Giả sử $c = \min\{a, b, c\}$, áp dụng bất đẳng thức trung bình lũy thừa và $(*)$, ta có

$$\left(\frac{1}{2}\left(\sqrt[3]{\left(\frac{2a}{b + c}\right)^2} + \sqrt[3]{\left(\frac{2b}{c + a}\right)^2}\right)\right)^{\frac{3}{2}} \ge \left(\frac{1}{2}\left(\sqrt{\frac{2a}{b + c}} + \sqrt{\frac{2b}{c + a}}\right)\right)^2 \ge \frac{2(a + b)}{a + b + 2c}.$$

Suy ra $\sqrt[3]{\left(\dfrac{2a}{b + c}\right)^2} + \sqrt[3]{\left(\dfrac{2b}{c + a}\right)^2} \ge 2\sqrt[3]{\left(\dfrac{2(a + b)}{a + b + 2c}\right)^2}$.

Đặt $t = \dfrac{2c}{a + b} \le 1$, ta quy bài toán về chứng minh $2\sqrt[3]{\left(\dfrac{2}{1 + t}\right)^2} + \sqrt[3]{t^2} \ge 3$. Khảo sát hàm số $f(t) = 2\sqrt[3]{\left(\dfrac{2}{t + 1}\right)^2} + \sqrt[3]{t^2}$ với $0 \le t \le 1$, ta được $f(t) \ge 3$. Đẳng thức xảy ra khi và chỉ khi $a = b = c$.

---

### Bài toán 7 *(Crux Mathematicorum)*
Cho $a, b, c$ là các số thực không âm sao cho không có hai số nào đồng thời bằng $0$. Chứng minh rằng

$$\sqrt{1 + \frac{48a}{b + c}} + \sqrt{1 + \frac{48b}{c + a}} + \sqrt{1 + \frac{48c}{a + b}} \ge 15.$$

**Lời giải.** Giả sử $c = \min\{a, b, c\}$. Áp dụng bất đẳng thức Minkovski và bổ đề $(*)$, ta có

$$\sqrt{1 + \frac{48a}{b + c}} + \sqrt{1 + \frac{48b}{c + a}} \ge \sqrt{4 + 48\left(\sqrt{\frac{a}{b + c}} + \sqrt{\frac{b}{c + a}}\right)^2} \ge 2\sqrt{1 + \frac{48(a + b)}{a + b + 2c}}.$$

Đặt $\sqrt{1 + \dfrac{48c}{a + b}} = t$, suy ra $1 \le t \le 5$ và $\dfrac{2c}{a + b} = \dfrac{t^2 - 1}{24}$. Khi đó

$$2\sqrt{1 + \frac{48(a + b)}{a + b + 2c}} = 2\sqrt{1 + \frac{48}{1 + \dfrac{2c}{a + b}}} = 2\sqrt{\frac{t^2 + 1175}{t^2 + 23}}.$$

Ta chỉ cần chứng minh $2\sqrt{\dfrac{t^2 + 1175}{t^2 + 23}} \ge 15 - t$. Bình phương hai vế và biến đổi, bất đẳng thức tương đương với

$$\frac{(t - 1)(19 - t)(t - 5)^2}{t^2 + 23} \ge 0 \quad (\text{đúng vì } 1 \le t \le 5).$$

Đẳng thức xảy ra khi và chỉ khi $a = b = c$ hoặc $a = b, c = 0$ và các hoán vị.

---

### Bài toán 8
Cho các số thực không âm $a, b, c$ thỏa mãn không có hai số nào đồng thời bằng $0$. Chứng minh rằng

$$\sqrt{\frac{a}{b + c}} + \sqrt{\frac{b}{c + a}} + \sqrt{\frac{c}{a + b}} \ge 2\sqrt{1 + \frac{abc}{(a + b)(b + c)(c + a)}}.$$

**Lời giải.** Không mất tổng quát, giả sử $c = \min\{a, b, c\}$. Áp dụng bổ đề $(*)$, ta có

$$\sqrt{\frac{a}{b + c}} + \sqrt{\frac{b}{c + a}} \ge 2\sqrt{\frac{a + b}{a + b + 2c}} = \frac{2}{\sqrt{1 + t}}, \quad \text{với } t = \frac{2c}{a + b}, \, 0 \le t \le 1.$$

Mặt khác ta có kết quả quen thuộc là $\dfrac{ab}{(a + c)(b + c)} \le \dfrac{1}{(1 + t)^2}$.

Do vậy, bất đẳng thức sẽ đúng nếu ta chứng minh được

$$\frac{2}{\sqrt{1 + t}} + \sqrt{\frac{t}{2}} \ge 2\sqrt{1 + \frac{t}{2(t + 1)^2}} \Leftrightarrow \frac{4}{t + 1} + \frac{t}{2} + 2\sqrt{\frac{2t}{t + 1}} \ge 4 + \frac{2t}{(t + 1)^2}.$$

Nếu $t = 0$ thì bất đẳng thức trở thành đẳng thức. Với $t > 0$, bất đẳng thức tương đương với

$$\frac{t}{2} + 2\sqrt{\frac{2t}{t + 1}} \ge \frac{2t(2t + 3)}{(t + 1)^2} \Leftrightarrow \frac{1}{2} + \frac{4}{\sqrt{2t(t + 1)}} \ge \frac{2(2t + 3)}{(t + 1)^2}.$$

Theo bất đẳng thức Cauchy ta có $\dfrac{1}{\sqrt{2t(t + 1)}} \ge \dfrac{2}{3t + 1}$. Do vậy chỉ cần chứng minh

$$\frac{1}{2} + \frac{8}{3t + 1} \ge \frac{2(2t + 3)}{(t + 1)^2} \Leftrightarrow \frac{(3t + 5)(t - 1)^2}{(3t + 1)(t + 1)^2} \ge 0 \quad (\text{đúng với mọi } t > 0).$$

Đẳng thức xảy ra khi và chỉ khi $a = b = c$ hoặc $a = b, c = 0$ hoặc các hoán vị.

---

### Bài toán 9 *(Khối B năm 2014)*
Cho $a, b, c$ là các số thực không âm và thỏa mãn điều kiện $(a + b)c > 0$. Tìm giá trị nhỏ nhất của biểu thức

$$P = \sqrt{\frac{a}{b + c}} + \sqrt{\frac{b}{c + a}} + \frac{c}{2(a + b)}.$$

**Lời giải.** Theo điều kiện bài toán chỉ có nhiều nhất một số trong $a, b$ bằng $0$. Cho $a = 0, b = c > 0$, ta được $P = \sqrt{m} + \dfrac{1}{2m}$ với $m = \dfrac{b}{c} > 0$. Ta có

$$\sqrt{m} + \frac{1}{2m} - \frac{3}{2} = \frac{(\sqrt{m} - 1)^2(2\sqrt{m} + 1)}{2m} \ge 0, \, \forall m > 0 \Rightarrow P \ge \frac{3}{2}.$$

Giả sử $a, b, c > 0$, áp dụng bất đẳng thức Cauchy, ta có $\dfrac{c}{2(a + b)} + \dfrac{1}{2} \ge \sqrt{\dfrac{c}{a + b}}$. Suy ra

$$P \ge \sqrt{\frac{a}{b + c}} + \sqrt{\frac{b}{c + a}} + \sqrt{\frac{c}{a + b}} - \frac{1}{2}.$$

Không mất tổng quát, giả sử $c = \min\{a, b, c\}$, đặt $t = \dfrac{c}{a + b} \in \left(0; \dfrac{1}{2}\right]$. Áp dụng bổ đề $(*)$ ta có

$$P \ge 2\sqrt{\frac{a + b}{a + b + 2c}} + \sqrt{\frac{c}{a + b}} - \frac{1}{2} = \frac{2}{\sqrt{1 + 2t}} + \sqrt{t} - \frac{1}{2}.$$

Mặt khác ta có:

$$\frac{2}{\sqrt{1 + 2t}} + \sqrt{t} - 2 > \frac{2}{t + 1} + \sqrt{t} - 2 = \frac{(\sqrt{t} - 1)^2\sqrt{t}}{t + 1} > 0, \quad \forall t \in \left(0; \frac{1}{2}\right].$$

Suy ra $P > 2 - \dfrac{1}{2} = \dfrac{3}{2}$. Vậy giá trị nhỏ nhất của $P$ là $\dfrac{3}{2}$, đạt được khi $a = 0, b = c > 0$ hoặc $b = 0, a = c > 0$.

---

## BÀI TẬP ĐỀ NGHỊ

1. *(Serbia and Montenegro, 2005)* Cho $a, b, c$ là các số thực dương. Chứng minh rằng
$$\frac{a}{\sqrt{b + c}} + \frac{b}{\sqrt{c + a}} + \frac{c}{\sqrt{a + b}} \ge \sqrt{\frac{3}{2}(a + b + c)}.$$
2. Cho $a, b, c$ là các số thực dương. Chứng minh rằng
$$\left(\frac{3}{2} + \frac{a}{b + c}\right)\left(\frac{3}{2} + \frac{b}{c + a}\right)\left(\frac{3}{2} + \frac{c}{a + b}\right) \ge 8.$$
3. Cho $a, b, c$ là các số thực dương. Tìm giá trị nhỏ nhất của biểu thức
$$P = \sqrt{\frac{a}{b + c}} + \sqrt{\frac{b}{c + a}} + \sqrt{\frac{c}{a + b}} + \frac{\sqrt{2}(a + b + c)}{\sqrt{ab} + \sqrt{bc} + \sqrt{ca}}.$$
4. *(Bất đẳng thức Schur)* Cho $a, b, c$ là các số thực không âm sao cho không có hai số nào đồng thời bằng $0$. Chứng minh rằng
$$\frac{a}{b + c} + \frac{b}{c + a} + \frac{c}{a + b} + \frac{4abc}{(a + b)(b + c)(c + a)} \ge 2.$$
5. *(Đề thi thử THPTQG 2016 của Trường THPT Trần Hưng Đạo, Đắk Nông)* Cho $a, b, c$ là các số thực dương và thỏa mãn điều kiện $c = \min\{a, b, c\}$. Hãy tìm giá trị nhỏ nhất của biểu thức
$$P = \sqrt{\frac{a}{b + c}} + \sqrt{\frac{b}{c + a}} + \frac{2\ln\left(\dfrac{6(a + b) + 4c}{a + b}\right)}{\sqrt[4]{\dfrac{8c}{a + b}}}.$$
