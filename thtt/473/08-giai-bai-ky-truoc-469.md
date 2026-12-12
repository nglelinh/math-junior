---
layout: thtt_article
title: "Giải bài kì trước (Các bài của Số 469)"
slug: 08-giai-bai-ky-truoc-469
section: "Giải bài kì trước"
author: "Việt Hải, Nguyễn Xuân Bình, Phạm Thị Bạch Ngọc, Nguyễn Thanh Hồng, Vũ Đình Hòa, Trần Hữu Nam, Nguyễn Minh Đức, Hồ Quang Vinh, Nguyễn Anh Dũng, Đặng Hùng Thắng, Nguyễn Văn Mậu, Nguyễn Minh Hà, Nguyễn Xuân Quang, Đinh Thái Quỳnh"
issue: 473
month: "11"
year: 2016
magazine_pages: "18–26"
pages: [20, 21, 22, 23, 24, 25, 26, 27, 28]
lang: vi
permalink: /thtt/473/08-giai-bai-ky-truoc-469/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/473/photos/header-giai-bai-ky-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kì trước">
</figure>

### Bài T1/469
*So sánh biểu thức $A$ và $B$ với $A = \dfrac{1}{2!} + \dfrac{2}{3!} + \dfrac{3}{4!} + \cdots + \dfrac{2015}{2016!}$; $B = 1{,}02015$, trong đó ký hiệu $n! = 1 \cdot 2 \cdot 3 \cdots n$.*

**Lời giải.** Biến đổi mỗi số hạng dưới dạng sau:

$$\frac{n}{(n+1)!} = \frac{(n+1) - 1}{(n+1)!} = \frac{n+1}{(n+1)!} - \frac{1}{(n+1)!} = \frac{1}{n!} - \frac{1}{(n+1)!}.$$

Cho $n$ lấy các giá trị lần lượt từ $1$ đến $2015$ được

$$A = \frac{1}{2!} + \frac{2}{3!} + \frac{3}{4!} + \cdots + \frac{2015}{2016!} = \frac{1}{1!} - \frac{1}{2!} + \frac{1}{2!} - \frac{1}{3!} + \cdots + \frac{1}{2015!} - \frac{1}{2016!} = 1 - \frac{1}{2016!} < 1 < B.$$

Vậy $A < B$. $\square$

*Nhận xét.* Nhiều bạn đọc ở Phú Thọ, Vĩnh Phúc, Hà Nội, Nghệ An và Quảng Ngãi có bài giải đúng, gọn. *(Việt Hải)*

---

### Bài T2/469
*Cho $5$ đoạn thẳng trong đó bất kì $3$ đoạn nào trong chúng cũng lập thành một tam giác. Chứng minh rằng trong số các tam giác được thành lập có ít nhất một tam giác là tam giác nhọn.*

**Lời giải.** Trước hết ta chứng minh một Bổ đề: *Nếu tam giác $MNP$ có góc $M$ tù thì $PN^2 > PM^2 + MN^2$.*  
Thật vậy, vẽ đường cao $PH$ thì $H$ nằm ngoài đoạn $MN$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/473/figures/giai-t2-469.svg' | relative_url }}" alt="Hình vẽ Bài T2/469">
  <figcaption>Hình vẽ Bài T2/469</figcaption>
</figure>

Theo định lí Pythagore ta có:

$$PN^2 = PH^2 + HN^2 = (PM^2 - HM^2) + (HM + MN)^2 = PM^2 + MN^2 + 2HM \cdot MN > PM^2 + MN^2.$$

Trở lại bài toán. Gọi độ dài $5$ đoạn thẳng đã cho là $a, b, c, d, e$. Không mất tính tổng quát có thể giả sử $a \le b \le c \le d \le e$. Giả sử trong các tam giác được thành lập không có tam giác nào là tam giác nhọn. Khi đó theo Bổ đề và định lí Pythagore ta có $c^2 \ge a^2 + b^2$, $d^2 \ge b^2 + c^2$, $e^2 \ge c^2 + d^2$, suy ra

$$e^2 \ge a^2 + 2b^2 + c^2 \ge a^2 + 2ab + b^2 = (a + b)^2 \Rightarrow e \ge a + b,$$

tức là từ $3$ đoạn thẳng $a, b, e$ không thể thành lập được một tam giác, điều này trái giả thiết. Vậy trong số các tam giác được thành lập có ít nhất một tam giác là tam giác nhọn. $\square$

*Nhận xét.* Bài toán tương đối khó, có rất ít bạn tham gia gửi bài. Một số bạn nhầm lẫn góc $C$ trong tam giác $CDE$ với góc $C$ trong tam giác $ABC$. Có duy nhất một bạn có lời giải đúng là Lê Hải Phong (6B, THCS Lý Nhật Quang, Đô Lương, Nghệ An). *(Nguyễn Xuân Bình)*

---

### Bài T3/469
*Cho $a, b, c$ là các số thực dương và $n$ là một số tự nhiên lớn hơn hoặc bằng $2$. Chứng minh*

$$\sqrt[n]{\frac{a}{a + nb}} + \sqrt[n]{\frac{b}{b + nc}} + \sqrt[n]{\frac{c}{c + na}} > 1.$$

**Lời giải.** Ta có

$$\sqrt[n]{\frac{a}{a + nb}} = \frac{a}{\sqrt[n]{a^{n-1}(a + nb)}} = \frac{a}{\sqrt[n]{a^n + n a^{n-1} b}}.$$

Mà $0 < a^n + n a^{n-1} b < (a + b)^n$ và $a, b, c$ là các số dương nên

$$\sqrt[n]{\frac{a}{a + nb}} = \frac{a}{\sqrt[n]{a^n + n a^{n-1} b}} > \frac{a}{\sqrt[n]{(a + b)^n}} = \frac{a}{a + b}.$$

Lại có $\dfrac{a}{a + b} > \dfrac{a}{a + b + c}$ nên

$$\sqrt[n]{\frac{a}{a + nb}} > \frac{a}{a + b + c}. \qquad (*)$$

Chứng minh tương tự, ta được $\sqrt[n]{\dfrac{b}{b + nc}} > \dfrac{b}{a + b + c}$; $\sqrt[n]{\dfrac{c}{c + na}} > \dfrac{c}{a + b + c}$.  
Cộng theo vế ba bất đẳng thức trên ta thu được

$$\sqrt[n]{\frac{a}{a + nb}} + \sqrt[n]{\frac{b}{b + nc}} + \sqrt[n]{\frac{c}{c + na}} > \frac{a}{a + b + c} + \frac{b}{a + b + c} + \frac{c}{a + b + c} = \frac{a + b + c}{a + b + c} = 1.$$

Bất đẳng thức đã được chứng minh. $\square$

*Nhận xét.* Mấu chốt của bài toán là chỉ ra và chứng minh BĐT $(*)$. Đa số các bạn sử dụng BĐT Cauchy cho $n$ số dương:

$$\sqrt[n]{a^{n-1}(a + nb)} = \sqrt[n]{\underbrace{a \cdot a \cdots a}_{n-1\text{ số }a}(a + nb)} \le \frac{\overbrace{a + a + \cdots + a}^{n-1\text{ số }a} + (a + nb)}{n} = \frac{na + nb}{n} = a + b,$$

do đó $\sqrt[n]{\dfrac{a}{a + nb}} = \dfrac{a}{\sqrt[n]{a^{n-1}(a + nb)}} \ge \dfrac{a}{a + b}$. Có bạn sử dụng BĐT Bernoulli: Với $x > -1$ và $0 < r < 1$ luôn có $(1 + x)^r \le 1 + rx$:

$$\sqrt[n]{\frac{a}{a + nb}} = \frac{1}{\left(1 + \dfrac{nb}{a}\right)^{\frac{1}{n}}} \ge \frac{1}{1 + \dfrac{nb}{a} \cdot \dfrac{1}{n}} = \frac{1}{1 + \dfrac{b}{a}} = \frac{a}{a + b}.$$

Tuyên dương các bạn có lời giải tốt đến từ Hà Nội, Vĩnh Phúc, Nghệ An, Thanh Hóa, Quảng Ngãi và Kon Tum. *(Phạm Thị Bạch Ngọc)*

---

### Bài T4/469
*Cho hình thoi $ABCD$ có $AB = 2a$. Gọi $R_1, R_2$ lần lượt là bán kính đường tròn ngoại tiếp các tam giác $ABC, ABD$. Chứng minh rằng $R_1 R_2 \ge 2a^2$. Dấu "$=$" xảy ra khi nào?*

**Lời giải.** Gọi $M$ là trung điểm của cạnh $AB$. Đường trung trực của đoạn $AB$ cắt các đường $AC$ và $BD$ tại $I$ và $J$. Khi đó $I$ và $J$ lần lượt là tâm đường tròn ngoại tiếp của các tam giác $ABD$ và $ABC$. Đặt $\widehat{BAC} = \alpha \Rightarrow \widehat{ABD} = 90^\circ - \alpha$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/473/figures/giai-t4-469.svg' | relative_url }}" alt="Hình vẽ Bài T4/469">
  <figcaption>Hình vẽ Bài T4/469</figcaption>
</figure>

Ta có:

$$\cos\alpha = \frac{AM}{AI} = \frac{a}{R_2} \qquad (1)$$

$$\sin\alpha = \cos(90^\circ - \alpha) = \frac{BM}{BJ} = \frac{a}{R_1} \qquad (2)$$

Từ $(1)$ và $(2)$ suy ra $\dfrac{a^2}{R_1^2} + \dfrac{a^2}{R_2^2} = \sin^2\alpha + \cos^2\alpha = 1 \Leftrightarrow \dfrac{1}{R_1^2} + \dfrac{1}{R_2^2} = \dfrac{1}{a^2}$.  
Áp dụng BĐT Cauchy ta có $\dfrac{1}{a^2} \ge \dfrac{2}{R_1 R_2} \Leftrightarrow R_1 R_2 \ge 2a^2$.  
Đẳng thức xảy ra khi và chỉ khi $R_1 = R_2$, hay $ABCD$ là hình vuông. $\square$

*Nhận xét.* 1) Có thể sử dụng tam giác đồng dạng để nhận được các hệ thức $(1)$ và $(2)$. 2) Tuyên dương các bạn có lời giải tốt ở Vĩnh Phúc, Hà Nội, Phú Thọ, Nghệ An và Quảng Trị. *(Nguyễn Thanh Hồng)*

---

### Bài T5/469
*Tìm nghiệm nguyên của phương trình: $\dfrac{11x}{5} - \sqrt{2x + 1} = 3y - \sqrt{4y - 1} + 2$.*

**Lời giải.** Để phương trình có nghĩa, ta có $x \ge -\dfrac{1}{2}, y \ge \dfrac{1}{4}$. Chuyển vế phương trình, ta có:

$$\frac{11x}{5} - 3y - 2 = \sqrt{2x + 1} - \sqrt{4y - 1}.$$

Vế trái của phương trình là một số hữu tỷ, cho nên có thể đặt nó là một số hữu tỷ $q$. Ta có:

$$\frac{11x}{5} - 3y - 2 = q \quad \text{và} \quad q = \sqrt{2x + 1} - \sqrt{4y - 1}. \qquad (*)$$

Chuyển $-\sqrt{4y - 1}$ sang trái và bình phương hai vế của phương trình, ta thu được

$$\sqrt{2x + 1} = q + \sqrt{4y - 1} \Rightarrow 2x + 1 = q^2 + 2q\sqrt{4y - 1} + 4y - 1.$$

Ta sẽ chứng minh $q = 0$. Thật vậy, nếu $q \ne 0$ thì do $2x + 1$ và $4y - 1$ là số nguyên, $q$ là số hữu tỷ, suy ra $\sqrt{4y - 1}$ là số hữu tỷ. Vì $4y - 1$ là số nguyên, cho nên $\sqrt{4y - 1}$ là số nguyên. Đặt $\sqrt{4y - 1} = 2k + 1$ thì sau khi bình phương hai vế đẳng thức, ta có vế trái chia $4$ dư $3$ còn vế phải chia cho $4$ dư $1$ là điều vô lý. Vậy $q = 0$.

Thay $q = 0$ vào $(*)$ ta có hệ phương trình: $\dfrac{11x}{5} - 3y - 2 = 0,\; \sqrt{2x + 1} - \sqrt{4y - 1} = 0$.  
Biến đổi, ta có hệ: $11x - 15y = 10,\; 2x - 4y = -2$. Hệ cuối cho ta $x = 5, y = 3$. Thử lại, nghiệm này thỏa mãn phương trình ban đầu, cho nên nó là nghiệm của bài toán. $\square$

*Nhận xét.* Tuyên dương các bạn có lời giải chặt chẽ ở Hà Nội, Kon Tum, Nghệ An và Phú Thọ (đặc biệt bạn Nguyễn Đình Tuấn đã chứng minh tổng quát: nếu $\sqrt{a} - \sqrt{b}$ là hữu tỷ và $a, b$ là số nguyên không chính phương thì $a = b$). *(Vũ Đình Hòa)*

---

### Bài T6/469
*Tìm $3$ số $x, y, z$ theo số thực dương $m$ thỏa mãn*

$$\begin{cases} x\sqrt{y - m} + y\sqrt{z - m} + z\sqrt{x - m} = 6m\sqrt{m} & (1) \\ x^2 + y^2 + z^2 = 12m^2. & (2) \end{cases}$$

**Lời giải.** ĐK: $x, y, z \ge m > 0$.  
Từ $(1)$, theo BĐT Bunyakovsky ta có:

$$36m^3 \le (x^2 + y^2 + z^2)(x + y + z - 3m) = 12m^2(x + y + z - 3m) \Leftrightarrow x + y + z \ge 6m. \qquad (3)$$

Lại có: $12m^2 = x^2 + y^2 + z^2 \ge \dfrac{(x + y + z)^2}{3} \Leftrightarrow x + y + z \le 6m. \qquad (4)$

Từ $(3)$ và $(4)$ suy ra $x + y + z = 6m$. Dấu "$=$" xảy ra khi dấu "$=$" trong $(3)$ và $(4)$ cùng xảy ra $\Leftrightarrow x = y = z = 2m$. $\square$

*Nhận xét.* 1) Bình phương hai vế của $(3)$ và sử dụng giả thiết $(2)$ dẫn đến $(x - y)^2 + (y - z)^2 + (z - x)^2 \le 0$, từ đó tìm được $x = y = z = 2m$. 2) Cách giải bằng phương pháp vectơ của một số bạn cũng cho lời giải ngắn gọn. 3) Bài toán không khó, rất đông bạn đọc trên cả nước giải đúng. *(Trần Hữu Nam)*

---

### Bài T7/469
*Tìm giá trị lớn nhất và giá trị nhỏ nhất của hàm số*

$$y = f(x) = \cos x + 4\cos\frac{x}{2} + 7\cos\frac{x}{4} + 6\cos\frac{x}{8}.$$

**Lời giải.**
- Ta có $f(x) = \cos x + 4\cos\dfrac{x}{2} + 7\cos\dfrac{x}{4} + 6\cos\dfrac{x}{8} \le 1 + 4 + 7 + 6 = 18$, $f(x) = 18 \Leftrightarrow \dfrac{x}{8} = 2k\pi \Leftrightarrow x = 16k\pi$ ($k \in \mathbb{Z}$).
- Ta lại có $\cos 2a + 2\cos a = 2\cos^2 a - 1 + 2\cos a = 2\left(\cos a + \dfrac{1}{2}\right)^2 - \dfrac{3}{2} \ge -\dfrac{3}{2}$, $\forall a \in \mathbb{R}$.  
  Do đó

$$f(x) = \left(\cos x + 2\cos\frac{x}{2}\right) + 2\left(\cos\frac{x}{2} + 2\cos\frac{x}{4}\right) + 3\left(\cos\frac{x}{4} + 2\cos\frac{x}{8}\right) \ge -\frac{3}{2}(1 + 2 + 3) = -9;$$

$f(x) = -9$ khi và chỉ khi $\cos\dfrac{x}{2} = \cos\dfrac{x}{4} = \cos\dfrac{x}{8} = -\dfrac{1}{2} \Leftrightarrow \dfrac{x}{8} = \pm\dfrac{2\pi}{3} + 2k\pi \Leftrightarrow x = \pm\dfrac{16\pi}{3} + 16k\pi$ ($k \in \mathbb{Z}$).

Vậy $\max f(x) = 18$, $\min f(x) = -9$. $\square$

*Nhận xét.* Bài toán bất đẳng thức lượng giác cơ bản, có ý hay; nhiều bạn ở Hà Nội, Nam Định, Thanh Hóa, Nghệ An, Đăk Lăk, Đăk Nông, Long An, Vĩnh Long, Cần Thơ, Cà Mau giải đúng. *(Nguyễn Minh Đức)*

---

### Bài T8/469
*Cho tam giác $ABC$, $M$ là trung điểm của cạnh $BC$. Chứng minh rằng nếu $\widehat{BAC} \le \dfrac{\pi}{2}$ thì $2AM \le \sqrt{2(AB^2 + AC^2)} \cdot \cos\dfrac{\widehat{BAC}}{2}$. Đẳng thức xảy ra khi nào?*

**Lời giải.** Đặt $BC = a, CA = b, AB = c$.  
Từ giả thiết $\widehat{BAC} \le \dfrac{\pi}{2}$, suy ra $b^2 + c^2 \ge a^2. \qquad (1)$  
Từ công thức tính độ dài đường trung tuyến, có $4AM^2 = 2(b^2 + c^2) - a^2. \qquad (2)$  
Áp dụng định lý côsin cho $\triangle ABC$, ta được

$$\cos^2\frac{\widehat{BAC}}{2} = \frac{1 + \cos\widehat{BAC}}{2} = \frac{(b + c)^2 - a^2}{4bc}. \qquad (3)$$

Từ $(2), (3)$ ta thấy BĐT cần chứng minh tương đương với

$$2(b^2 + c^2) - a^2 \le 2(b^2 + c^2) \cdot \frac{(b + c)^2 - a^2}{4bc}$$

$$\Leftrightarrow 4bc(b^2 + c^2) - 2bc \cdot a^2 \le (b^2 + c^2)(b + c)^2 - a^2(b^2 + c^2)$$

$$\Leftrightarrow (b^2 + c^2)(b - c)^2 - a^2(b^2 + c^2 - 2bc) \ge 0 \Leftrightarrow (b - c)^2(b^2 + c^2 - a^2) \ge 0.$$

Rõ ràng bất đẳng thức này đúng, do $(1)$. Đẳng thức xảy ra khi và chỉ khi $b^2 + c^2 - a^2 = 0$ hoặc $b = c$, nghĩa là khi $\triangle ABC$ hoặc vuông tại $A$, hoặc cân tại $A$, với $\widehat{BAC} \le \dfrac{\pi}{2}$. $\square$

*Nhận xét.* Rất nhiều bạn tham gia giải đúng; một số bạn xét điều kiện dấu đẳng thức còn bỏ sót trường hợp $\triangle ABC$ vuông tại $A$. *(Hồ Quang Vinh)*

---

### Bài T9/469
*Cho $x, y, z$ là các số thực dương thỏa mãn $xyz = 1$. Chứng minh rằng*

$$x + y + z + xy + yz + zx \le 3 + \left(\frac{x}{y}\right)^n + \left(\frac{y}{z}\right)^n + \left(\frac{z}{x}\right)^n \quad \text{với } n \in \mathbb{N}^*.$$

**Lời giải.** Trước hết ta chứng minh rằng: *Nếu $a, b, c$ là các số dương thỏa mãn $abc = 1$, $n \in \mathbb{N}$, $n > 1$ thì $a^n + b^n + c^n \ge a + b + c$ $(1)$.*  
Thật vậy, ta có $a + b + c \ge 3\sqrt[3]{abc} = 3$. Áp dụng bất đẳng thức Cauchy cho $n$ số thực dương: $a^n + 1 + 1 + \cdots + 1 \ge na$ (vế trái có $n - 1$ số $1$); tương tự $b^n + 1 + 1 + \cdots + 1 \ge nb$, $c^n + 1 + 1 + \cdots + 1 \ge nc$.  
Cộng theo vế ba bất đẳng thức trên, ta được:

$$a^n + b^n + c^n + 3(n - 1) \ge n(a + b + c) \Rightarrow a^n + b^n + c^n \ge (a + b + c) + (n - 1)(a + b + c - 3) \ge a + b + c.$$

Bất đẳng thức $(1)$ được chứng minh. Đẳng thức xảy ra khi và chỉ khi $a = b = c = 1$.

Áp dụng bất đẳng thức $(1)$, ta có:

$$3 + \left(\frac{x}{y}\right)^n + \left(\frac{y}{z}\right)^n + \left(\frac{z}{x}\right)^n \ge 3 + \frac{x}{y} + \frac{y}{z} + \frac{z}{x}. \qquad (2)$$

Bây giờ ta chứng minh

$$x + y + z + xy + yz + zx \le 3 + \frac{x}{y} + \frac{y}{z} + \frac{z}{x}. \qquad (3)$$

Vì $xyz = 1$ nên có các số dương $a, b, c$ thỏa mãn $x = \dfrac{a}{b}, y = \dfrac{c}{a}, z = \dfrac{b}{c}$. Thay vào $(3)$, ta được

$$\frac{a}{b} + \frac{c}{a} + \frac{b}{c} + \frac{c}{b} + \frac{b}{a} + \frac{a}{c} \le \frac{a^2}{bc} + \frac{c^2}{ab} + \frac{b^2}{ca} + 3$$

$$\Leftrightarrow bc(b + c) + ca(c + a) + ab(a + b) \le a^3 + b^3 + c^3 + 3abc. \qquad (4)$$

Vai trò của $a, b, c$ như nhau. Giả sử $a \ge b \ge c$. Ta có $(4)$ tương đương với

$$a(a - b)(a - c) + b(b - c)(b - a) + c(c - a)(c - b) \ge 0.$$

Vì $c(c - a)(c - b) \ge 0$; $a(a - b)(a - c) + b(b - c)(b - a) = (a - b)(a^2 - ac - b^2 + bc) = (a - b)^2(a + b - c) \ge 0$ nên bất đẳng thức đúng. Đẳng thức xảy ra $\Leftrightarrow x = y = z = 1$.

Từ $(2)$ và $(3)$ suy ra điều phải chứng minh. Đẳng thức xảy ra khi và chỉ khi $x = y = z = 1$. $\square$

*Nhận xét.* Một số bạn chứng minh $(1)$ bằng tính lồi của $f(x) = x^n$ trên $(0; +\infty)$ (BĐT Jensen). Tuyên dương các bạn có lời giải tốt ở Sơn La, Hưng Yên, Hà Nội, Nghệ An, Phú Yên và Đăk Nông. *(Nguyễn Anh Dũng)*

---

### Bài T10/469
*Tìm số nguyên dương $n$ lớn nhất sao cho tồn tại dãy $n$ số dương đôi một phân biệt $x_1, x_2, \ldots, x_n$ thỏa mãn tính chất: Với mọi $i, j$ phân biệt thuộc $\{1, 2, \ldots, n\}$, luôn có*

$$\frac{x_i}{x_j} + \frac{x_j}{x_i} + 8(\sqrt{3} - 2) \ge (7 - 4\sqrt{3})\left(\frac{1}{x_i x_j} + x_i x_j\right).$$

**Lời giải.** *(Của bạn Đặng Quang Anh, 10T chuyên Lam Sơn, Thanh Hóa).* Không giảm tổng quát giả sử $0 < x_1 < x_2 < \cdots < x_n$. Khi đó với $i > j$:

$$(1) \Leftrightarrow \frac{x_i^2 + x_j^2}{x_i x_j} + 8(\sqrt{3} - 2) \ge \frac{(7 - 4\sqrt{3})(x_i^2 x_j^2 + 1)}{x_i x_j}$$

$$\Leftrightarrow (x_i - x_j)^2 \ge (7 - 4\sqrt{3})(1 + x_i x_j)^2 = (2 - \sqrt{3})^2 (1 + x_i x_j)^2.$$

Do $i > j$ nên $x_i > x_j \Rightarrow \dfrac{x_i - x_j}{1 + x_i x_j} \ge 2 - \sqrt{3}. \qquad (2)$

Do $\forall i \in \{1, 2, \ldots, n\}$, $x_i > 0 \Rightarrow \exists a_i \in \left(0, \dfrac{\pi}{2}\right)$ sao cho $\tan a_i = x_i$. Thay vào $(2)$ ta có

$$\tan(a_i - a_j) \ge \tan\frac{\pi}{12} \quad (3) \Rightarrow a_i - a_j \ge \frac{\pi}{12},\; \forall i > j.$$

Nếu $n \ge 7$ thì $a_n - a_1 = (a_n - a_{n-1}) + \cdots + (a_2 - a_1) \ge \dfrac{(n - 1)\pi}{12} \ge \dfrac{\pi}{2} \Rightarrow$ vô lý, vì $a_n, a_1 \in \left(0, \dfrac{\pi}{2}\right)$. Do đó $n \le 6$.

Với $n = 6$, lấy $a \in \left(0, \dfrac{\pi}{12}\right)$ và $a_i = a + \dfrac{(i - 1)\pi}{12}$ ($i = 1, \ldots, 6$). Khi đó $a_i \in \left(0, \dfrac{\pi}{2}\right)$ ($i = 1, \ldots, 6$). Đặt $x_i = \tan a_i$ ($i = 1, \ldots, 6$) thì $x_i$ là $6$ số dương phân biệt và với $i > j$ ta có $(3)$ thỏa mãn. Thật vậy

$$\frac{x_i - x_j}{1 + x_i x_j} = \tan(a_i - a_j) = \tan\left(\frac{(i - j)\pi}{12}\right) \ge \tan\frac{\pi}{12} = 2 - \sqrt{3}.$$

Vậy số nguyên dương lớn nhất cần tìm là $n = 6$. $\square$

*Nhận xét.* Tuyên dương các bạn có lời giải tốt ở Đăk Lăk, Bắc Ninh, Nghệ An, Nam Định, Hưng Yên, Vĩnh Long và Quảng Nam. *(Đặng Hùng Thắng)*

---

### Bài T11/469
*Tìm tất cả các hàm số $f: \mathbb{R}^+ \to \mathbb{R}$ thỏa mãn điều kiện*

$$f\left(\frac{x + y}{2016}\right) = \frac{f(x) + f(y)}{2015},\quad \forall x, y \in \mathbb{R}^+. \qquad (1)$$

**Lời giải.** *(Theo đa số các bạn).* Theo $(1)$, ta có

$$f\left(\frac{x}{2016}\right) = f\left(\frac{\frac{x}{2} + \frac{x}{2}}{2016}\right) = \frac{f\left(\frac{x}{2}\right) + f\left(\frac{x}{2}\right)}{2015} = \frac{2f\left(\frac{x}{2}\right)}{2015},\quad \forall x \in \mathbb{R}^+. \qquad (2)$$

Kết hợp $(1)$ và $(2)$, ta thu được

$$\frac{2f\left(\frac{x + y}{2}\right)}{2015} = f\left(\frac{x + y}{2016}\right) = \frac{f(x) + f(y)}{2015},\quad \forall x, y \in \mathbb{R}^+.$$

Suy ra $f(x) + f(y) = 2f\left(\dfrac{x + y}{2}\right)$, $\forall x, y \in \mathbb{R}^+$, hay

$$f(2x) + f(2y) = 2f(x + y),\quad \forall x, y \in \mathbb{R}^+. \qquad (3)$$

Từ $(3)$ ta thu được:

$$2f\left(\frac{x}{2} + y\right) = f(x) + f(2y),\quad \forall x, y \in \mathbb{R}^+ \qquad (4)$$

$$2f\left(\frac{x}{2} + y\right) = 2f\left(\frac{x + y}{2} + \frac{y}{2}\right) = f(x + y) + f(y),\quad \forall x, y \in \mathbb{R}^+. \qquad (5)$$

Từ $(4)$ và $(5)$ suy ra $f(x) + f(2y) = f(x + y) + f(y)$, $\forall x, y \in \mathbb{R}^+$ $(6)$.  
Từ $(3)$ và $(6)$, ta thu được

$$2f(x) + 2f(2y) = 2f(x + y) + 2f(y) = f(2x) + f(2y) + 2f(y),\quad \forall x, y \in \mathbb{R}^+$$

hay $f(2x) - 2f(x) = f(2y) - 2f(y)$, $\forall x, y \in \mathbb{R}^+ \Leftrightarrow f(2x) - 2f(x) = c$, $c \in \mathbb{R}$, $\forall x \in \mathbb{R}^+$ $(7)$.  
Từ $(3)$ và $(7)$ ta thu được $f(x + y) = f(x) + f(y) + c$, $\forall x, y \in \mathbb{R}^+$.  
Bằng phương pháp quy nạp, từ đây suy ra $f(nx) = nf(x) + (n - 1)c$ $(8)$.

Kết hợp $(1)$ và $(8)$ ta có

$$f(x) = f\left(\frac{x + 2015x}{2016}\right) = \frac{f(x) + f(2015x)}{2015} = \frac{2016f(x) + 2014c}{2015},\quad \forall x \in \mathbb{R}^+$$

$\Leftrightarrow f(x) = -2014c$, $\forall x \in \mathbb{R}^+$. Thế vào $(1)$ ta thu được $c = 0$. Vậy $f(x) \equiv 0$. $\square$

*Nhận xét.* Nhiều bạn không để ý đến tập xác định $\mathbb{R}^+$ nên thế ngay $x = 0$ vào $(1)$ — lời giải như vậy không được chấp nhận. Tuyên dương các bạn giải đúng ở Hà Tĩnh, Nghệ An, Quảng Ngãi, Thái Bình và Thanh Hóa. *(Nguyễn Văn Mậu)*

---

### Bài T12/469
*Cho hai đường tròn $(O)$ và $(O_1)$ cắt nhau tại $B, C$; $M$ là trung điểm của $BC$. Điểm $A$ chạy trên $(O)$ và khác $B, C$. $AB, CA$ theo thứ tự cắt $(O_1)$ tại $F, E$; $P, Q$ theo thứ tự là hình chiếu của $M$ trên $BE, CF$. Dựng hình bình hành $MPKQ$. Chứng minh rằng $AK$ luôn đi qua một điểm cố định.*

**Lời giải.**

**Bổ đề.** *Cho tam giác $ABC$, $(O, R)$ là đường tròn ngoại tiếp, $BE, CF$ là các đường cao, $M, N$ theo thứ tự là trung điểm của $BC, EF$. Khi đó $\overrightarrow{AO} \parallel \overrightarrow{NM}$ và $\dfrac{\overline{AO}}{\overline{NM}} = \dfrac{1}{\sin^2 A}$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/473/figures/giai-t12-469-h1.svg' | relative_url }}" alt="Hình 1 Bài T12/469 — Bổ đề">
  <figcaption>Hình 1</figcaption>
</figure>

*Chứng minh.* Gọi $H$ là trực tâm $\triangle ABC$; $K$ là trung điểm của $AH$ (h.1). Dễ thấy $AOMK$ là hình bình hành. Do đó $\overrightarrow{AO} = \overrightarrow{KM}$ $(1)$.  
Từ $(1)$ suy ra $\overrightarrow{AO} \parallel \overrightarrow{NM}$. Vì $BE \perp AC; CF \perp AB; MB = MC; KA = KH$ nên $ME = \dfrac{1}{2}BC = MF$; $KE = \dfrac{1}{2}EF = KF$. Kết hợp với $NE = NF$, suy ra $MK$ đi qua $N$ và $MK \perp EF$. Từ đó, theo kết quả về đường tròn Euler, suy ra $\widehat{KEM} = 90^\circ$. Vậy tam giác $EMK$ vuông tại $E$ và $EN$ là đường cao $(2)$. Dễ thấy $EM = \dfrac{1}{2}BC = R\sin A$; $EK = \dfrac{1}{2}AH = R|\cos A|$ $(3)$.

Từ $(1), (2)$ và $(3)$, theo hệ thức lượng trong tam giác vuông, suy ra

$$\frac{\overline{AO}}{\overline{NM}} = \frac{\overline{KM}}{\overline{NM}} = \frac{KM}{NM} = \frac{KM}{KM - KN} = \frac{1}{1 - \dfrac{KN}{KM}} = \frac{1}{1 - \dfrac{EK^2}{MK^2}} = \frac{1}{1 - \cos^2 A} = \frac{1}{\sin^2 A}.$$

Tóm lại $\overrightarrow{AO} \parallel \overrightarrow{NM}$ và $\dfrac{\overline{AO}}{\overline{NM}} = \dfrac{1}{\sin^2 A}$.

**Trở lại giải bài toán T12/469.**  
Gọi $R, S$ theo thứ tự là hình chiếu của $B, C$ trên $CF, BE$; $G = BR \cap CS$; $L$ là giao điểm thứ hai của $O_1C$ và $(O)$; $(O_2)$ là đường tròn ngoại tiếp $\triangle BCG$; $r, r_2$ theo thứ tự là bán kính của $(O), (O_2)$ (h.2, h.3).

*Trường hợp 1:* $\overrightarrow{O_1C} \uparrow\uparrow \overrightarrow{O_1L}$. Dễ thấy

$$\overrightarrow{KR} + \overrightarrow{KS} = \overrightarrow{MR} - \overrightarrow{MK} + \overrightarrow{MS} - \overrightarrow{MK} = \overrightarrow{MR} + \overrightarrow{MS} - 2\overrightarrow{MK} = \overrightarrow{MR} + \overrightarrow{MS} - 2(\overrightarrow{MP} + \overrightarrow{MQ})$$

$$= \overrightarrow{MR} + \overrightarrow{MS} - \overrightarrow{CS} - \overrightarrow{BR} = \overrightarrow{MR} + \overrightarrow{MS} - \overrightarrow{CM} - \overrightarrow{MS} - \overrightarrow{BM} - \overrightarrow{MR} = \vec{0}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/473/figures/giai-t12-469-h2.svg' | relative_url }}" alt="Hình 2 Bài T12/469 — Trường hợp 1">
  <figcaption>Hình 2</figcaption>
</figure>

Do đó $K$ là trung điểm của $RS$ $(1)$. Dễ thấy

$$(LB, LO_1) \equiv (LB, LC) \equiv (OB, OM) \equiv (OB, OO_2) \equiv -(OO_2, OB) \pmod{\pi};$$

$$(BL, BO_1) \equiv (BL, CL) + (O_1C, O_1M) + (O_1M, O_1B) \pmod{\pi}$$

$$\equiv (BA, CA) + (EC, EB) + (FC, FB) \equiv (BF, CF) + (EC, EB) + (FC, FB) \equiv (FC, EB) \pmod{\pi}$$

$$\equiv (GB, GC) \equiv (O_2B, O_2O_1) \equiv -(O_2O_1, O_2B) \pmod{\pi}.$$

Do đó các tam giác $LBO_1, OO_2B$ đồng dạng ngược hướng. Vậy, chú ý rằng $\overrightarrow{O_1C} \uparrow\uparrow \overrightarrow{O_1L}$, ta có

$$(\overrightarrow{O_1C}, \overrightarrow{O_1B}) \equiv (\overrightarrow{O_1L}, \overrightarrow{O_1B}) \equiv -(\overrightarrow{BO}, \overrightarrow{BO_2}) \equiv -(\overrightarrow{OB}, \overrightarrow{O_2B}) \pmod{2\pi}. \qquad (2)$$

Từ $(2)$, chú ý rằng $BE \perp CG$, suy ra

$$(\overrightarrow{OA}, \overrightarrow{O_2G}) \equiv (\overrightarrow{OA}, \overrightarrow{OB}) + (\overrightarrow{OB}, \overrightarrow{O_2B}) + (\overrightarrow{O_2B}, \overrightarrow{O_2G}) \pmod{2\pi}$$

$$\equiv 2(CA, CB) + (\overrightarrow{OB}, \overrightarrow{O_2B}) + 2(CB, CG) \equiv 2(CA, CG) + (\overrightarrow{OB}, \overrightarrow{O_2B}) \pmod{2\pi}$$

$$\equiv 2\big((CE, BE) + (BE, CG)\big) + (\overrightarrow{OB}, \overrightarrow{O_2B}) \equiv 2\left((CE, BE) + \frac{\pi}{2}\right) + (\overrightarrow{OB}, \overrightarrow{O_2B}) \pmod{2\pi}$$

$$\equiv 2(EC, EB) + \pi + (\overrightarrow{OB}, \overrightarrow{O_2B}) \equiv (\overrightarrow{O_1C}, \overrightarrow{O_1B}) + \pi + (\overrightarrow{OB}, \overrightarrow{O_2B}) \equiv \pi \pmod{2\pi}.$$

Do đó $\overrightarrow{AO} \uparrow\downarrow \overrightarrow{GO_2}$ $(3)$. Từ $(2)$ suy ra $O_2$ cố định. Do đó $r_2$ không đổi $(4)$.  
Từ $(1), (3)$ và $(4)$, theo bổ đề trên, suy ra

$$\frac{\overline{AO}}{\overline{KM}} = \frac{\overline{AO}}{\overline{GO_2}} \cdot \frac{\overline{GO_2}}{\overline{KM}} = -\frac{r}{r_2} \cdot \frac{1}{\sin^2\widehat{BGC}} = -\frac{r}{r_2} \cdot \left(\frac{2r_2}{BC}\right)^2 = -\frac{4r r_2}{BC^2}. \qquad (5)$$

Từ $(3), (4)$ và $(5)$, theo bổ đề trên, suy ra $AK$ và $OO_1$ cắt nhau tại một điểm, ký hiệu là $N$, và $\dfrac{\overline{NO}}{\overline{NM}} = \dfrac{\overline{AO}}{\overline{KM}} = -\dfrac{4r r_2}{BC^2}$ (không đổi). Điều đó có nghĩa là $AK$ luôn đi qua một điểm cố định, điểm $N$.

*Trường hợp 2:* $\overrightarrow{O_1C} \uparrow\downarrow \overrightarrow{O_1L}$. Tương tự trường hợp 1, $\overrightarrow{AO} \uparrow\uparrow \overrightarrow{GO_2}$ và $\dfrac{\overline{AO}}{\overline{KM}} = \dfrac{4r r_2}{BC^2}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/473/figures/giai-t12-469-h3.svg' | relative_url }}" alt="Hình 3 Bài T12/469 — Trường hợp 2">
  <figcaption>Hình 3</figcaption>
</figure>

Nếu $\dfrac{4r r_2}{BC^2} = 1$ thì, chú ý rằng $\dfrac{4r r_2}{BC^2} = \dfrac{BO}{BM} \cdot \dfrac{BO_2}{BM}$; $\dfrac{BO}{BM} \ge 1$; $\dfrac{BO_2}{BM} \ge 1$, suy ra $\dfrac{BO}{BM} = 1$; $\dfrac{BO_2}{BM} = 1$. Vậy $O \equiv M \equiv O_2$.  
Do đó $0 \equiv \dfrac{\pi}{2} - \dfrac{\pi}{2} \equiv (GB, GC) - (BA, CA) \equiv (CF, BE) - (BF, CE) \equiv (CF, BE) + (CE, BF) \equiv (CF, BF) + (CE, BE) \equiv 2(CF, BF) \equiv (\overrightarrow{CO_1}, \overrightarrow{BO_1}) \pmod{\pi}$.  
Điều đó có nghĩa là $B, C, O_1$ thẳng hàng. Nói cách khác $O_1 \equiv M$. Vậy $O \equiv O_1$, mâu thuẫn.

Tóm lại $\dfrac{4r r_2}{BC^2} \ne 1$. Do đó, tương tự như trường hợp 1, $AK$ và $OO_1$ cắt nhau tại một điểm, ký hiệu là $N$, và $\dfrac{\overline{NO}}{\overline{NM}} = \dfrac{\overline{AO}}{\overline{KM}} = \dfrac{4r r_2}{BC^2}$ (không đổi).  
Vậy $AK$ luôn đi qua điểm $N$ cố định. $\square$

*Nhận xét.* Bài toán này khó, chỉ có chín bạn tham gia giải (ở Phú Thọ, Bắc Ninh, Vĩnh Phúc, Thanh Hóa, Nghệ An, Hà Tĩnh), tuy nhiên cả chín bạn đều không khắc phục được tính chất phép chứng minh phụ thuộc hình vẽ. *(Nguyễn Minh Hà)*

---

### Bài L1/469
*Đoạn mạch xoay chiều gồm một cuộn dây mắc nối tiếp với tụ điện có điện dung $C$. Đặt vào đoạn mạch điện áp $u = U_0 \cos\omega t$ thì cường độ dòng điện trong mạch sớm pha góc $\varphi_1$ so với điện áp $u$ và điện áp hiệu dụng giữa hai đầu cuộn dây là $30\text{ V}$. Khi thay $C$ bằng tụ có điện dung $C' = 3C$ thì cường độ dòng điện trong mạch trễ pha góc $\varphi_2 = \dfrac{\pi}{2} - \varphi_1$ so với điện áp $u$ và điện áp hiệu dụng giữa hai đầu cuộn dây là $90\text{ V}$. Hãy xác định $U_0$.*

**Lời giải.** Điện áp hai đầu cuộn dây: $U_d = 30\text{ V}$ và $U'_d = 90\text{ V}$ nên $Z = 3Z'$

$$\Rightarrow \sqrt{R^2 + (Z_L - Z_C)^2} = 3\sqrt{R^2 + (Z_L - Z_{C'})^2} \Rightarrow \left(\frac{Z_L - Z_C}{R}\right)^2 = 8 + 9\left(\frac{Z_L - Z_{C'}}{R}\right)^2.$$

Hay $\tan^2\varphi_1 = 8 + 9\tan^2\left(\dfrac{\pi}{2} - \varphi_1\right)$.  
Phương trình trên có nghiệm: $\tan\varphi_1 = -3$, suy ra $\tan\varphi_2 = \dfrac{1}{3}$, do đó ta có:

$$\begin{cases} Z_L - Z_C = -3R \\ Z_L - \dfrac{Z_C}{3} = \dfrac{R}{3}. \end{cases}$$

Từ đó ta tìm được: $Z_L = 2R;\; Z_C = 5R$. Thay vào biểu thức:

$$U_d = 30\text{ V} = \frac{U}{\sqrt{R^2 + (Z_L - Z_C)^2}}\sqrt{R^2 + Z_L^2}$$

ta tính được $U = 30\sqrt{2}\text{ V} \Rightarrow U_0 = 60\text{ (V)}$. $\square$

*Nhận xét.* Chỉ có bạn Nguyễn Việt Đức (11A9, THPT Dương Quảng Hàm, Văn Giang, Hưng Yên) gửi lời giải và giải đúng. *(Nguyễn Xuân Quang)*

---

### Bài L2/469
*Hai vật nhỏ dao động với các phương trình là $x_1 = A\sin\omega t$ và $x_2 = A\sin 2\omega t$, với $A = 6\text{ cm}$ và với tốc độ cực đại của vật $1$ là $v_{1\max} = 4\pi\text{ (cm/s)}$; chúng cùng khởi hành từ vị trí cân bằng $O$, theo chiều dương. Hỏi sau đó bao lâu chúng lại gặp nhau (lần đầu) và đi cùng chiều hay ngược chiều.*

**Lời giải.** Phương trình dao động được viết lại:

$$x_1 = A\cos\left(\omega t - \frac{\pi}{2}\right) \quad \text{và} \quad x_2 = A\cos\left(2\omega t - \frac{\pi}{2}\right).$$

Ta có: $A^2 = x^2 + \dfrac{v^2}{\omega^2} \Rightarrow A_{\max}^2 = \dfrac{v_{\max}^2}{\omega^2} \Rightarrow \omega = \omega_1 = \dfrac{v_{\max 1}}{A} = \dfrac{4\pi}{6} = \dfrac{2\pi}{3}\text{ (rad/s)}$ và $\omega_2 = 2\omega = \dfrac{4\pi}{3}\text{ (rad/s)}$.  
$T = T_1 = \dfrac{2\pi}{\omega} = \dfrac{2\pi A}{4\pi} = 0{,}5A = 3\text{ (s)}$ và $T_2 = 0{,}5T_1 = 1{,}5\text{ (s)}$.

Khi hai vật gặp nhau thì $x_1 = x_2 \Rightarrow A\cos\left(\omega t - \dfrac{\pi}{2}\right) = A\cos\left(2\omega t - \dfrac{\pi}{2}\right)$:

$$\Rightarrow 2\omega t - \frac{\pi}{2} = \omega t - \frac{\pi}{2} + 2k\pi \qquad (1)$$

$$\text{và } 2\omega t - \frac{\pi}{2} = -\left(\omega t - \frac{\pi}{2}\right) + 2k\pi. \qquad (2)$$

Từ $(1)$: $\omega t = 2k\pi \Rightarrow t = \dfrac{2k\pi}{\omega} = 0{,}5kA = kT = 3k$ với $k = 0, 1, 2, 3, \ldots$ $(3)$.  
Từ $(2)$: $3\omega t^* = (2n + 1)\pi \Rightarrow t^* = \dfrac{(2n + 1)\pi}{3\omega} = n + 0{,}5$ với $n = 0, 1, 2, 3, \ldots$ $(4)$.

Từ $(3)$: Các thời điểm gặp nhau là $T = 0;\; T;\; 2T;\; 3T; \ldots$ $(5)$ và $t^* = \dfrac{T}{6};\; \dfrac{3T}{6};\; \dfrac{5T}{6};\; \dfrac{7T}{6}; \ldots$ $(6)$.  
Từ $(5)$ và $(6)$ ta được: $t = 0;\; \dfrac{T}{6};\; \dfrac{3T}{6};\; \dfrac{5T}{6};\; T;\; \dfrac{7T}{6};\; \dfrac{9T}{6};\; \dfrac{11T}{6};\; 2T;\; \dfrac{13T}{6}; \ldots$  
Vậy hai vật gặp nhau lần đầu sau lúc khởi hành là:

$$t = \frac{T}{6} = \frac{3}{6} = 0{,}5\text{ (s)}. \quad \square$$

*Nhận xét.* Tuyên dương các bạn có lời giải đúng ở Vĩnh Long, Long An, Hà Nội, Hưng Yên và Hải Dương. *(Đinh Thái Quỳnh)*
