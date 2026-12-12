---
layout: thtt_article
title: "Giải bài kì trước (Các bài của Số 465)"
slug: 09-giai-bai-ky-truoc-465
section: "Giải bài kì trước"
author: "Ban Biên tập & Cộng tác viên"
issue: 469
month: "07"
year: 2016
magazine_pages: "18–27"
pages: [20, 21, 22, 23, 24, 25, 26, 27, 28, 29]
lang: vi
permalink: /thtt/469/09-giai-bai-ky-truoc-465/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/469/photos/header-giai-bai.webp' | relative_url }}" alt="Chuyên mục Giải bài kỳ trước">
</figure>

### Bài T1/465
Đặt $S = 1 \cdot 2^0 + 2 \cdot 2^1 + 3 \cdot 2^2 + \dots + 2016 \cdot 2^{2015}$ và quy ước $2^0 = 1$. Hãy so sánh $S$ với số $2015 \cdot 2^{2016}$.

**Lời giải.**

*Cách 1.* Ta biến đổi số lũy thừa $2^n = 2^{n+1} - 2^n$ với $n = 1, 2, \dots, 2015$, thay vào $S$ được:

$$S = 1 \cdot 2^0 + 2 \cdot 2^1 + 3 \cdot 2^2 + \dots + 2015 \cdot 2^{2014} + 2016 \cdot 2^{2015}$$

$$= 1 + 2(2^2 - 2^1) + 3(2^3 - 2^2) + \dots + 2015(2^{2015} - 2^{2014}) + 2016(2^{2016} - 2^{2015})$$

$$= -1 + (1 \cdot 2^1 - 2 \cdot 2^1) + (2 \cdot 2^2 - 3 \cdot 2^2) + \dots + (2015 \cdot 2^{2015} - 2016 \cdot 2^{2015}) + 2016 \cdot 2^{2016}$$

$$= 2016 \cdot 2^{2016} - 1 - (2^1 + 2^2 + \dots + 2^{2015}) \quad (*).$$

Đặt $A = 2^1 + 2^2 + \dots + 2^{2015}$, ta có

$$A = (2^2 - 2^1) + (2^3 - 2^2) + \dots + (2^{2015} - 2^{2014}) + (2^{2016} - 2^{2015}) = 2^{2016} - 2.$$

Thay vào $(*)$ được $S = 2016 \cdot 2^{2016} - 1 - (2^{2016} - 2) = 2015 \cdot 2^{2016} + 1 > 2015 \cdot 2^{2016}$.

*Cách 2.* Ta biến đổi $(n + 1)2^n = n \cdot 2^{n+1} - (n - 1)2^n$ với $n = 1, 2, \dots, 2015$, thay vào $S$ được:

$$S = 1 + (1 \cdot 2^2 - 0 \cdot 2^1) + (2 \cdot 2^3 - 1 \cdot 2^2) + \dots + (2014 \cdot 2^{2015} - 2013 \cdot 2^{2014}) + (2015 \cdot 2^{2016} - 2014 \cdot 2^{2015})$$

$$= 2015 \cdot 2^{2016} + 1 > 2015 \cdot 2^{2016}. \quad \square$$

*Nhận xét.* Nhiều bạn ở Phú Thọ, Vĩnh Phúc, Nghệ An, Hà Tĩnh, Quảng Ngãi có lời giải đúng, trình bày rõ ràng. *(Việt Hải)*

---

### Bài T2/465
Cho tam giác $ABC$ vuông tại $A$, $AB < AC$. Trên tia đối của tia $AB$ lấy điểm $D$ sao cho $BD = AC$; trên tia đối của tia $CA$ lấy điểm $E$ sao cho $CE = AD$. Tia $DC$ cắt $BE$ tại $F$. Tính số đo góc $\widehat{CFB}$.

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/469/figures/hinh-t2-465.svg' | relative_url }}" alt="Hình vẽ giải bài T2/465">
  <figcaption>Hình vẽ bài T2/465</figcaption>
</figure>

Qua $B$ vẽ đường thẳng vuông góc với $BD$ cắt đường thẳng qua $C$ và song song với $BE$ tại $K$. Khi đó ta có $BK \parallel CE$, $KC \parallel BE$, suy ra $\triangle BKC = \triangle CEB$ (g.c.g) nên $BK = CE = AD$, mà $BD = AC$ (gt) suy ra $\triangle BKD = \triangle ADC$ (c.g.c).

Từ đó ta có: $DK = DC$ $(1)$; $\widehat{KDB} = \widehat{ACD}$, mà $\widehat{ACD} + \widehat{ADC} = 90^\circ$ nên $\widehat{KDB} + \widehat{ADC} = 90^\circ$, hay góc $\widehat{KDC}$ là góc vuông $(2)$.

Từ $(1)$ và $(2)$ suy ra $\triangle DKC$ là tam giác vuông cân, do đó $\widehat{DCK} = 45^\circ$. Ta lại có $\widehat{CFB} = \widehat{DCK}$ (đồng vị). Vậy $\widehat{CFB} = 45^\circ$. $\square$

*Nhận xét.* Bài toán tương đối dễ, có nhiều cách giải; tất cả các bạn gửi bài đều có lời giải đúng (tiêu biểu các bạn ở Hà Nội, Vĩnh Phúc, Nghệ An, Hà Tĩnh, Quảng Ngãi, Kon Tum). *(Nguyễn Xuân Bình)*

---

### Bài T3/465
Cho $a, b, c$ là các số nguyên dương thỏa mãn $\dfrac{a^2 + 1}{bc} + \dfrac{b^2 + 1}{ca} + \dfrac{c^2 + 1}{ab}$ là một số nguyên dương. Chứng minh rằng

$$(a, b, c) \le \left[\sqrt[3]{a + b + c}\right],$$

trong đó kí hiệu $(a, b, c)$ là ước chung lớn nhất của các số $a, b, c$ và $[x]$ là số nguyên lớn nhất không vượt quá $x$.

**Lời giải.** Theo giả thiết đầu bài ta có

$$\frac{a^2 + 1}{bc} + \frac{b^2 + 1}{ca} + \frac{c^2 + 1}{ab} = \frac{a^3 + b^3 + c^3 + a + b + c}{abc}$$

là số nguyên. Suy ra $abc \mid (a^3 + b^3 + c^3 + a + b + c)$, và do đó $d^3 \mid (a^3 + b^3 + c^3 + a + b + c)$, với $d = (a, b, c)$ là ước số chung lớn nhất của $a, b, c$.

Hiển nhiên $d^3 \mid (a^3 + b^3 + c^3)$, suy ra $d^3 \mid (a + b + c)$, và do đó $d^3 \le a + b + c$.

Do $d$ là số nguyên, cho nên $d \le \left[\sqrt[3]{a + b + c}\right]$, là điều cần phải chứng minh. $\square$

*Nhận xét.* Tuyên dương các bạn có lời giải tốt đến từ Hà Nội, Nghệ An, Quảng Ngãi, Phú Thọ, Thanh Hóa, Vĩnh Phúc. *(Vũ Đình Hòa)*

---

### Bài T4/465
Cho tam giác $ABC$ vuông tại $A$ ($AB < AC$) có $BC = 2 + 2\sqrt{3}$ *(bản in ghi thiếu hệ số $2$ trước $\sqrt{3}$ ở đề, lời giải dùng $2 + 2\sqrt{3}$)*. Đường tròn nội tiếp tam giác $ABC$ có bán kính bằng $1$. Tính số đo các góc $B$ và $C$.

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/469/figures/hinh-t4-465.svg' | relative_url }}" alt="Hình vẽ giải bài T4/465">
  <figcaption>Hình vẽ bài T4/465</figcaption>
</figure>

Gọi $I$ là tâm của đường tròn nội tiếp tam giác $ABC$, $H$ là tiếp điểm của đường tròn $(I)$ với cạnh $BC$.

Đặt $HB = x$, $HC = y$, ta có

$$BC = x + y = 2 + 2\sqrt{3} \quad (1)$$

và $AB = x + 1$, $AC = y + 1$.

Áp dụng định lí Pythagore cho $\triangle ABC$, ta có

$$AB^2 + AC^2 = BC^2 \Leftrightarrow (x + 1)^2 + (y + 1)^2 = (x + y)^2 \Leftrightarrow xy = x + y + 1 \quad (2).$$

Từ $(1)$ và $(2)$ suy ra $xy = 3 + 2\sqrt{3}$ $(3)$.

Từ $(1)$ và $(3)$, suy ra $x$ và $y$ là hai nghiệm của phương trình $X^2 - 2(1 + \sqrt{3})X + 3 + 2\sqrt{3} = 0$.

Vì $AB < AC$ nên $x < y$, do đó $x = \sqrt{3}$, $y = 2 + \sqrt{3}$.

Lại có $\tan\widehat{IBH} = \dfrac{IH}{BH} = \dfrac{1}{\sqrt{3}}$, suy ra $\widehat{IBH} = 30^\circ$.

Vậy $\widehat{ABC} = 60^\circ$, $\widehat{ACB} = 30^\circ$. $\square$

*Nhận xét.* Bài toán không khó, nhiều bạn ở Thanh Hóa, Phú Thọ, Hải Dương, Nghệ An, Vĩnh Phúc, Quảng Ngãi, Kon Tum, Sơn La có lời giải tốt. *(Nguyễn Thanh Hồng)*

---

### Bài T5/465
Giải phương trình

$$\frac{1}{\sqrt{x + 1}} + \frac{1}{\sqrt{2x + 1}} + \frac{1}{\sqrt{1 - 2x}} = \frac{4\sqrt{10}}{5}.$$

*(Lưu ý: đề in nhầm $\sqrt{2x - 1}$ thành $\sqrt{1 - 2x}$; lời giải sử dụng đúng $\sqrt{1 - 2x}$.)*

**Lời giải.** ĐK: $\begin{cases} x + 1 > 0 \\ 2x + 1 > 0 \\ 1 - 2x > 0 \end{cases} \Leftrightarrow -\dfrac{1}{2} < x < \dfrac{1}{2}$.

Trước hết ta chứng minh hai bất đẳng thức: Với $a > 0, b > 0$ luôn có

$$\frac{1}{a} + \frac{1}{b} \ge \frac{4}{a + b} \quad (1) \qquad \text{và} \qquad a + b \le \sqrt{2(a^2 + b^2)} \quad (2).$$

Thật vậy, từ $(a - b)^2 \ge 0$ suy ra $a^2 + b^2 \ge 2ab \Rightarrow (a + b)^2 \ge 4ab \Rightarrow \dfrac{a + b}{ab} \ge \dfrac{4}{a + b} \Rightarrow \dfrac{1}{a} + \dfrac{1}{b} \ge \dfrac{4}{a + b}$ $(1)$.

Lại có $a^2 + b^2 \ge 2ab \Rightarrow 2(a^2 + b^2) \ge (a + b)^2 \Rightarrow a + b \le \sqrt{2(a^2 + b^2)}$ $(2)$.

Áp dụng BĐT $(1)$ và $(2)$ ta có:

$$\frac{1}{\sqrt{2x + 1}} + \frac{1}{\sqrt{1 - 2x}} \ge \frac{4}{\sqrt{2x + 1} + \sqrt{1 - 2x}} \ge \frac{4}{\sqrt{2(2x + 1 + 1 - 2x)}} = 2.$$

Do $-\dfrac{1}{2} < x < \dfrac{1}{2}$ nên $\sqrt{1 + x} < \sqrt{\dfrac{3}{2}} \Rightarrow \dfrac{1}{\sqrt{x + 1}} > \dfrac{\sqrt{6}}{3}$.

Suy ra

$$\frac{1}{\sqrt{x + 1}} + \frac{1}{\sqrt{2x + 1}} + \frac{1}{\sqrt{1 - 2x}} > \frac{\sqrt{6}}{3} + 2 > \frac{4\sqrt{10}}{5}.$$

Do đó phương trình đã cho vô nghiệm. $\square$

*Nhận xét.* Có thể giải bằng cách dùng BĐT $\dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c} \ge \dfrac{9}{a + b + c}$ và BĐT Bunyakovsky:

$$\text{VT} \ge \frac{9}{\sqrt{x + 1} + \sqrt{2x + 1} + \sqrt{1 - 2x}} \ge \frac{9}{\sqrt{(1 + 2 + 1)\left(x + 1 + x + \dfrac{1}{2} + 1 - 2x\right)}} = \frac{9}{\sqrt{10}} = \frac{9\sqrt{10}}{10} > \frac{4\sqrt{10}}{5} = \text{VP}.$$

Tuyên dương các bạn có lời giải tốt đến từ Hà Nội, Phú Thọ, Vĩnh Phúc, Nghệ An, Thanh Hóa, TP. Hồ Chí Minh. *(Phạm Thị Bạch Ngọc)*

---

### Bài T6/465
Giải hệ phương trình

$$\begin{cases} e^x = y + \sqrt{z^2 + 1} \\ e^y = z + \sqrt{x^2 + 1} \\ e^z = x + \sqrt{y^2 + 1}. \end{cases}$$

**Lời giải.** Giả sử $z = \min\{x, y, z\}$.

- **Nếu $z \ge 0$**, khi đó $x, y \ge z \ge 0$. Vì $x \ge z$ nên

$$e^x - e^z = y - x + \sqrt{z^2 + 1} - \sqrt{y^2 + 1} \ge 0 \Rightarrow y - x \ge \sqrt{y^2 + 1} - \sqrt{z^2 + 1} \ge 0 \Rightarrow y \ge x.$$

Với $y \ge x \ge z$, ta có:

$$e^y - e^z = (z - x) + \left(\sqrt{x^2 + 1} - \sqrt{y^2 + 1}\right) \le 0 \Rightarrow y \le z.$$

Như vậy $y \ge x \ge z \ge y \Rightarrow x = y = z$.

- **Nếu $z < 0$** thì từ $e^z = x + \sqrt{y^2 + 1} < 1 \Rightarrow x < 0$. Tương tự, có $y < 0$.

Ta có $e^x - e^y = (y - z) + \left(\sqrt{z^2 + 1} - \sqrt{x^2 + 1}\right) \ge 0 \Rightarrow x \ge y \Rightarrow x^2 \le y^2$. Vì $y \ge z$ nên

$$e^y - e^z = (z - x) + \left(\sqrt{x^2 + 1} - \sqrt{y^2 + 1}\right) \dots$$

*(từ $y \ge z$ có $e^y - e^x = (z - y) + (\sqrt{x^2 + 1} - \sqrt{z^2 + 1}) \le 0$, hoặc $e^z - e^x$ cho $z \ge x$)*:

$$e^y - e^z \dots \Rightarrow z - x \ge \sqrt{y^2 + 1} - \sqrt{x^2 + 1} \ge 0 \Rightarrow z \ge x.$$

Như vậy $z \ge x \ge y \ge z \Rightarrow x = y = z$.

Nghĩa là trong mọi trường hợp, ta có $x = y = z$. Thay vào hệ phương trình trong đầu bài được

$$e^x = x + \sqrt{x^2 + 1} \Leftrightarrow x = \ln\left(x + \sqrt{x^2 + 1}\right) \Leftrightarrow x - \ln\left(x + \sqrt{x^2 + 1}\right) = 0.$$

Xét hàm số $f(x) = x - \ln\left(x + \sqrt{x^2 + 1}\right)$, $x \in \mathbb{R}$.

Ta có $f'(x) = 1 - \dfrac{1}{\sqrt{x^2 + 1}} \ge 0, \, \forall x \in \mathbb{R}$ và $f'(x) = 0 \Leftrightarrow x = 0$ nên hàm số $f(x)$ liên tục, đồng biến trên $\mathbb{R}$.

Lại có $f(0) = 0$ nên phương trình $f(x) = 0$ có nghiệm duy nhất $x = 0$.

Vậy hệ phương trình có nghiệm duy nhất là $(x; y; z) = (0; 0; 0)$. $\square$

*Nhận xét.* Một số bạn đã giả thiết $x \le y \le z$ là không đúng vì vai trò của $x, y, z$ chỉ hoán vị vòng quanh. Tuyên dương các bạn có bài giải tốt đến từ Đắk Lắk, Nam Định, Hà Nội, Long An, Thanh Hóa. *(Nguyễn Anh Dũng)*

---

### Bài T7/465
Số nào lớn hơn: $\sin(\cos x)$ hay $\cos(\sin x)$?

**Lời giải.**

*Cách 1 (Của bạn Trần Quang Minh, 11A1, THPT Đông Thụy Anh, Thái Thụy, Thái Bình).* Xét $f(x) = \cos(\sin x) - \sin(\cos x)$ trên $\mathbb{R}$. Vì $f(x)$ là hàm tuần hoàn chu kỳ $2\pi$ nên ta chỉ cần xét $f(x)$ trên $[-\pi, \pi]$. Lại có

$$f(-x) = \cos(\sin(-x)) - \sin(\cos(-x)) = \cos(\sin x) - \sin(\cos x) = f(x)$$

nên $f(x)$ là hàm chẵn. Vậy ta chỉ cần xét $f(x)$ trên $[0; \pi]$, khi đó $\sin x \ge 0$, $\cos x \ge -1$. Theo BĐT Bunyakovsky ta có:

$$\cos x + \sin x \le \sqrt{2}\cdot\sqrt{\sin^2 x + \cos^2 x} = \sqrt{2} < \frac{\pi}{2} \quad (*) \Rightarrow \cos x < \frac{\pi}{2} - \sin x.$$

Vì hàm $g(t) = \sin t$ đồng biến trên $\left[-\dfrac{\pi}{2}; \dfrac{\pi}{2}\right]$ nên với $-1 \le \cos x < \dfrac{\pi}{2} - \sin x < \dfrac{\pi}{2}$ thì

$$\sin(\cos x) < \sin\left(\frac{\pi}{2} - \sin x\right) \Leftrightarrow \sin(\cos x) < \cos(\sin x).$$

Do đó $f(x) > 0, \, \forall x \in [0; \pi]$. Vậy $f(x) > 0, \, \forall x \in \mathbb{R}$, hay $\cos(\sin x) > \sin(\cos x), \, \forall x \in \mathbb{R}$.

*Cách 2 (của nhiều bạn).* Xét hiệu

$$T = \cos(\sin x) - \sin(\cos x) = \sin\left(\frac{\pi}{2} - \sin x\right) - \sin(\cos x)$$

$$= 2\cos\left(\frac{\pi}{4} - \frac{\sin x - \cos x}{2}\right)\cdot\sin\left(\frac{\pi}{4} - \frac{\sin x + \cos x}{2}\right).$$

Ta có $|\sin x - \cos x| = \left|\sqrt{2}\sin\left(x - \dfrac{\pi}{4}\right)\right| \le \sqrt{2} < \dfrac{\pi}{2} \Rightarrow 0 < \dfrac{\pi}{4} - \dfrac{\sqrt{2}}{2}\sin\left(x - \dfrac{\pi}{4}\right) < \dfrac{\pi}{2} \Rightarrow \cos\left(\dfrac{\pi}{4} - \dfrac{\sin x - \cos x}{2}\right) > 0$.

Tương tự $|\sin x + \cos x| = \left|\sqrt{2}\sin\left(x + \dfrac{\pi}{4}\right)\right| \le \sqrt{2} < \dfrac{\pi}{2} \Rightarrow 0 < \dfrac{\pi}{4} - \dfrac{\sqrt{2}}{2}\sin\left(x + \dfrac{\pi}{4}\right) < \dfrac{\pi}{2} \Rightarrow \sin\left(\dfrac{\pi}{4} - \dfrac{\sin x + \cos x}{2}\right) > 0$.

Suy ra $\cos(\sin x) - \sin(\cos x) > 0$. Vậy $\cos(\sin x) > \sin(\cos x)$. $\square$

*Nhận xét.* Ngoài bạn Minh, nhiều bạn ở Hà Nội, Bắc Ninh, Thanh Hóa, Nghệ An, Quảng Nam, Vĩnh Long, Tiền Giang, Tây Ninh, Khánh Hòa, Long An có lời giải tốt. *(Trần Hữu Nam)*

---

### Bài T8/465
Cho $A, B, C$ là ba góc của một tam giác. Chứng minh rằng

$$\frac{1}{\sin A} + \frac{1}{\sin B} + \frac{1}{\sin C} \le \frac{2}{3}\left(\cot\frac{A}{2} + \cot\frac{B}{2} + \cot\frac{C}{2}\right).$$

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/469/figures/hinh-t8-465.svg' | relative_url }}" alt="Hình vẽ giải bài T8/465">
  <figcaption>Hình vẽ bài T8/465</figcaption>
</figure>

Gọi $(I)$ là đường tròn nội tiếp $\triangle ABC$. Giả sử $(I)$ tiếp xúc với $BC, CA, AB$ thứ tự tại $D, E, F$. Kí hiệu $S$ là diện tích $\triangle ABC$, $r$ là bán kính đường tròn $(I)$. Đặt $BC = a, AC = b, AB = c$.

Ta có $\cot\dfrac{A}{2} = \cot\widehat{IAE} = \dfrac{AE}{IE} = \dfrac{b + c - a}{2r}$.

Tương tự $\cot\dfrac{B}{2} = \dfrac{a + c - b}{2r}$; $\cot\dfrac{C}{2} = \dfrac{a + b - c}{2r}$.

Do đó

$$\frac{2}{3}\left(\cot\frac{A}{2} + \cot\frac{B}{2} + \cot\frac{C}{2}\right) = \frac{a + b + c}{3r} \quad (1).$$

Mặt khác

$$\frac{1}{\sin A} + \frac{1}{\sin B} + \frac{1}{\sin C} = \frac{ab + bc + ca}{2S} = \frac{ab + bc + ca}{r(a + b + c)} \quad (2).$$

Rõ ràng $(a + b + c)^2 \ge 3(ab + bc + ca)$, nên từ $(1)$ và $(2)$ ta thấy

$$\frac{1}{\sin A} + \frac{1}{\sin B} + \frac{1}{\sin C} \le \frac{2}{3}\left(\cot\frac{A}{2} + \cot\frac{B}{2} + \cot\frac{C}{2}\right) \quad (\text{đpcm}).$$

Đẳng thức xảy ra khi và chỉ khi $a = b = c$, hay $\triangle ABC$ đều. $\square$

*Nhận xét.* Nhiều bạn ở Hà Nội, Vĩnh Phúc, Bắc Ninh, Hưng Yên, Nam Định, Thanh Hóa, Nghệ An, Hà Tĩnh, Quảng Bình, Quảng Nam, Đắk Lắk, Tây Ninh, Long An, Vĩnh Long, Cà Mau có lời giải gọn đẹp. *(Hồ Quang Vinh)*

---

### Bài T9/465
Tìm giá trị dương lớn nhất của số thực $T$ sao cho với mọi $a, b, c$ dương thỏa mãn điều kiện $abc = 1$ thì bất đẳng thức sau luôn đúng:

$$\frac{a + b}{b(a + 1)} + \frac{b + c}{c(b + 1)} + \frac{c + a}{a(c + 1)} \ge T.$$

**Lời giải.** Ta có nhận xét sau:

$$(b + c)(c + a) - c(a + 1)(b + 1) = bc + c^2 + ab + ca - abc - bc - ca - c$$

$$= c^2 + ab - abc - c = c^2 + \frac{1}{c} - 1 - c = (c^2 - 1) - \frac{c^2 - 1}{c} = \frac{(c - 1)^2(c + 1)}{c} \ge 0.$$

Suy ra $(b + c)(c + a) \ge c(a + 1)(b + 1)$.

Tương tự $(c + a)(a + b) \ge a(b + 1)(c + 1)$ và $(a + b)(b + c) \ge b(c + 1)(a + 1)$.

Nhân theo vế ba bất đẳng thức ta có $(a + b)(b + c)(c + a) \ge (a + 1)(b + 1)(c + 1)$.

Do đó, áp dụng bất đẳng thức Cauchy cho ba số thực dương:

$$\frac{a + b}{b(a + 1)} + \frac{b + c}{c(b + 1)} + \frac{c + a}{a(c + 1)} \ge 3\sqrt[3]{\frac{(a + b)(b + c)(c + a)}{abc(a + 1)(b + 1)(c + 1)}} \ge 3.$$

Đẳng thức xảy ra khi và chỉ khi $a = b = c = 1$. Bởi vậy số thực $T$ lớn nhất thỏa mãn bài toán là $T = 3$. $\square$

*Nhận xét.* Nhiều bạn ở Phú Thọ, Hà Nội, Nam Định, Thanh Hóa, Nghệ An, Thừa Thiên Huế, Quảng Trị, Đắk Lắk, Long An có lời giải tốt. *(Nguyễn Minh Đức)*

---

### Bài T10/465
Tìm tất cả các số nguyên dương $x, y$ sao cho $x^2$ chia hết cho $2xy^2 - y^3 + 1$.

**Lời giải.** *(Theo đa số các bạn).*

Với $y = 1$ thì $2x \mid x^2$ khi $x = 2n$ với $n \in \mathbb{N}^*$. Vậy $(x; y) = (2n; 1), \, n \in \mathbb{N}^*$ là nghiệm.

Xét $y > 1$ và giả sử $m \in \mathbb{N}^*$ thỏa mãn điều kiện $x^2 = m(2xy^2 - y^3 + 1)$ hay

$$x^2 - (2my^2)x + (my^3 - m) = 0 \quad (1).$$

Để phương trình bậc hai $(1)$ có nghiệm nguyên $x$ thì $\Delta = 4m^2y^4 - 4my^3 + 4m$ phải là số chính phương. Để ý rằng vì $y > 1, m \in \mathbb{N}^*$ nên $4m(y^2 - 1) + (y - 1)^2 > 0$, do đó

$$4m^2y^4 - 4my^3 + 4m < (2my^2 - y + 1)^2 \quad (2).$$

Mặt khác, do $m \in \mathbb{N}^*$ và $y > 1$ nên $4m(y^2 + 1) > (y + 1)^2$, suy ra

$$4m^2y^4 - 4my^3 + 4m > (2my^2 - y - 1)^2 \quad (3).$$

Từ $(2)$ và $(3)$ suy ra

$$4m^2y^4 - 4my^3 + 4m = (2my^2 - y)^2 \Leftrightarrow y^2 = 4m \Leftrightarrow y = 2k, \, k \in \mathbb{N}^* \quad (4).$$

Từ $(4)$ suy ra $x^2 = k^2(8xk^2 - 8k^3 + 1) \Leftrightarrow x^2 - 8k^4x + 8k^5 - k^2 = 0$ $(5)$.

Phương trình $(5)$ có hai nghiệm nguyên:

$$x = \frac{8k^4 + 2k(4k^3 - 1)}{2} = 8k^4 - k \qquad \text{và} \qquad x = \frac{8k^4 - 2k(4k^3 - 1)}{2} = k.$$

Vậy khi $y > 1$ thì phương trình đã cho có hai họ nghiệm $(x; y) = (k; 2k)$ và $(x; y) = (8k^4 - k; 2k)$ với $k \in \mathbb{N}^*$.

*Kết luận:* Có tất cả 3 họ số nguyên dương $(x; y)$ thỏa mãn là: $(2k; 1)$, $(k; 2k)$ và $(8k^4 - k; 2k)$ với $k \in \mathbb{N}^*$. $\square$

*Nhận xét.* Nhiều bạn gửi lời giải nhưng thiếu họ nghiệm $(8k^4 - k; 2k)$. Các bạn có lời giải đúng đến từ Hà Nội, Quảng Bình, Thừa Thiên Huế. *(Nguyễn Văn Mậu)*

---

### Bài T11/465
Tìm tất cả các hàm đơn điệu $f : (0; +\infty) \to \mathbb{R}$ thỏa mãn điều kiện sau

$$f(x + y) = x^{2016}f\left(\frac{1}{x^{2015}}\right) + y^{2016}f\left(\frac{1}{y^{2015}}\right) \quad (1)$$

với mọi $x, y$ dương.

**Lời giải.** Cho $x = y$ từ $(1)$ ta có

$$f(2x) = 2x^{2016}f\left(\frac{1}{x^{2015}}\right) \Rightarrow x^{2016}f\left(\frac{1}{x^{2015}}\right) = \frac{f(2x)}{2}.$$

Cho $x = 1$ ta được $f(2) = 2f(1)$ $(2)$. Vậy $(1)$ trở thành

$$f(x + y) = \frac{f(2x) + f(2y)}{2} \quad (3).$$

Từ đó

$$f(x + y + z) = \frac{f(2x + 2y) + f(2z)}{2} = \frac{\dfrac{f(4x) + f(4y)}{2} + f(2z)}{2} = \frac{f(4x) + f(4y) + 2f(2z)}{4} \quad (4).$$

Tương tự đổi chỗ $y$ và $z$:

$$f(x + y + z) = \frac{f(4x) + f(4z) + 2f(2y)}{4} \quad (5).$$

Từ $(4)$ và $(5)$ suy ra $f(4y) + 2f(2z) = f(4z) + 2f(2y)$. Thay $y, z$ bởi $\dfrac{y}{2}, \dfrac{z}{2}$ ta được $\forall y, z > 0$:

$$f(2y) - 2f(y) = f(2z) - 2f(z).$$

Cho $z = 1 \Rightarrow f(2y) - 2f(y) = f(2) - 2f(1) = 0$ (do $(2)$). Khi đó $(3)$ trở thành $f(x + y) = f(x) + f(y)$.

Ta đã biết kết quả: "Nếu $f$ là hàm cộng tính và đơn điệu thì $f(x) = ax, \, a \in \mathbb{R}$."

Vậy $f(x) = ax$. Thử lại thấy $f(x) = ax, \, \forall x > 0, \, a \in \mathbb{R}$ thỏa mãn bài toán. $\square$

*Nhận xét.* Bạn Trần Bá Khôi (11T2, THPT chuyên ĐHSP Hà Nội) có lời giải tốt. *(Đặng Hùng Thắng)*

---

### Bài T12/465
Cho tam giác $ABC$ cân tại $A$ có $\widehat{A} < 90^\circ$, đường cao $CD$. Gọi $E$ là trung điểm của $BD$, $M$ là trung điểm của $CE$, phân giác của góc $\widehat{BDC}$ cắt $CE$ tại $P$. Đường tròn tâm $C$ bán kính $CD$ cắt $AC$ tại $Q$. Gọi $K = PQ \cap AM$. Chứng minh rằng tam giác $CKD$ vuông.

**Lời giải.** *(Theo bạn Nguyễn Đức Bảo, 10A1, THPT chuyên Phan Bội Châu, TP. Vinh, Nghệ An).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/469/figures/hinh-t12-465.svg' | relative_url }}" alt="Hình vẽ giải bài T12/465">
  <figcaption>Hình vẽ bài T12/465</figcaption>
</figure>

Gọi $T$ là giao điểm của $DP$ và đường tròn tâm $C$ bán kính $CD$; $S, L$ theo thứ tự là giao điểm của $QD, QB$ và $BC, KC$; $N$ là giao điểm của $FM$ và $AC$; $F$ là hình chiếu của $D$ trên $BC$.

Vì $CD \perp AB$; $\widehat{BDT} = \widehat{TDC}$ nên

$$\widehat{DCT} = 2\widehat{DQT} = 2\widehat{BDT} = \widehat{BDT} + \widehat{TDC} = \widehat{BDC} = 90^\circ.$$

Vì $CD = CQ$; $AB = AC$; $CD \perp AB$ nên

$$\widehat{QSC} = 180^\circ - \widehat{CDQ} - \widehat{BCQ} = 180^\circ - \frac{180^\circ - \widehat{DCQ}}{2} - \frac{180^\circ - \widehat{DAC}}{2} = \frac{\widehat{DCQ} + \widehat{DAC}}{2} = \frac{90^\circ}{2} = 45^\circ.$$

Vậy $CT \perp CD$; $QT \perp BC$. Kết hợp với $BD \perp CD$; $DF \perp BC$, suy ra $CT \parallel DB$; $QT \parallel DF$ $(1)$.

Vì $DF \perp BF$; $ED = EB$ nên $\widehat{EFB} = \widehat{EBF} = \widehat{ACB}$. Do đó $QC \parallel FE$ $(2)$.

Từ $(1)$ và $(2)$ suy ra $CE, TD, QF$ đồng quy. Điều đó có nghĩa là $P, Q, F$ thẳng hàng.

Vì $EF \parallel CN$; $ME = MC$ nên $CNEF$ là hình bình hành. Do đó $MF = MN$; $EF \parallel AC$ $(3)$.

Từ $(3)$, áp dụng định lí Menelaus cho tam giác $NQF$ và cát tuyến $KMA$, suy ra

$$1 = \frac{KQ}{KF}\cdot\frac{MF}{MN}\cdot\frac{AN}{AQ} = \frac{KQ}{KF}\cdot\frac{AN}{AQ} \Rightarrow \frac{KQ}{KF} = \frac{AQ}{AN} \quad (4).$$

Từ $(3)$ và $(4)$, áp dụng định lí Menelaus cho tam giác $BQF$ và cát tuyến $KCL$, theo định lí Thales và chú ý rằng $AB = AC$, suy ra

$$1 = \frac{KQ}{KF}\cdot\frac{CF}{CB}\cdot\frac{LB}{LQ} = \frac{AQ}{AN}\cdot\frac{AE}{AB}\cdot\frac{LB}{LQ} = \frac{AQ}{AN}\cdot\frac{AN}{AC}\cdot\frac{LB}{LQ} = \frac{AQ}{AB}\cdot\frac{LB}{LQ} \Rightarrow \frac{LB}{LQ} = \frac{AB}{AQ}.$$

Do đó $AL$ là phân giác của góc $\widehat{BAQ}$. Kết hợp với $AB = AC$, suy ra $LB = LC$.

Vậy $\widehat{QBC} = \widehat{KCF}$ $(5)$.

Vì $CQ = CD$; $\widehat{CDB} = 90^\circ$; $DF \perp BC$ nên $CQ^2 = CD^2 = CF \cdot CB$. Do đó $\triangle CBQ \backsim \triangle CQF$.

Vậy $\widehat{QBC} = \widehat{FQC}$ $(6)$.

Từ $(5)$ và $(6)$ suy ra $\widehat{KCF} = \widehat{FQC}$. Do đó $\triangle FKC \backsim \triangle FCQ$.

Từ đó, chú ý rằng $AB = AC$; $\widehat{CDB} = 90^\circ$; $DF \perp BC$, suy ra $\widehat{FKC} = \widehat{FCQ} = \widehat{DBC} = \widehat{FDC}$.

Do đó tứ giác $DKCF$ nội tiếp. Vậy $\widehat{CKD} = \widehat{CFD} = 90^\circ$ (đpcm). $\square$

*Nhận xét.* Bài toán khó, ngoài bạn Bảo còn 6 bạn tham gia giải đến từ Thái Bình, Thanh Hóa, Quảng Bình, Bình Phước. *(Nguyễn Minh Hà)*

---

### Bài L1/465
Một bình hình trụ cách nhiệt, kín hai đầu, đặt thẳng đứng, được ngăn làm hai phần bởi một pittông mỏng, nặng, dẫn nhiệt lý tưởng. Ban đầu hai phần có thể tích bằng nhau, chứa cùng một lượng khí lý tưởng đơn nguyên tử ở áp suất $p$, nhiệt độ $T$. Buông pittông, nó dịch chuyển xuống dưới một khoảng nào đó và dừng lại ở vị trí cân bằng khi mà hiệu áp suất của khí ở trên và ở dưới bằng $\Delta p$. Tính độ biến thiên nhiệt độ của khí khi đó. Nhiệt dung của pittông và của thành bình không đáng kể.

**Lời giải.** Kí hiệu diện tích pittông là $S$, khối lượng pittông là $m$, thể tích hình trụ là $2V$, số mol khí là $2n$. Khi đó trạng thái ban đầu của khí thỏa mãn phương trình: $pV = nRT$ $(1)$.

Sau khi thả pittông thì nó chuyển về vị trí cân bằng và hạ xuống một đoạn là $h$. Nhiệt độ của khối khí khi đó tăng $\Delta T$, áp suất phần dưới của hình trụ tăng một lượng $\Delta p_1$, còn phần trên giảm một lượng $\Delta p_2$ so với ban đầu. Khi đó lượng khí ở dưới và trên pittông thỏa mãn các phương trình sau:

$$(p + \Delta p_1)(V - Sh) = nR(T + \Delta T) \quad (2),$$

$$(p - \Delta p_2)(V + Sh) = nR(T + \Delta T) \quad (3).$$

*(Lưu ý: bản in ghi nhầm dấu ở phương trình $(3)$ là $(p + \Delta p_2)(V - Sh)$.)*

Vì pittông sau khi hạ xuống ở trạng thái cân bằng nên ta có:

$$\Delta p_1 + \Delta p_2 = \Delta p = \frac{mg}{S} \quad (4).$$

Khi pittông hạ xuống, độ giảm thế năng là $mgh$ chuyển thành độ biến thiên nội năng $\dfrac{3}{2}(2n)R\Delta T$. Do đó $mgh = 3nR\Delta T$, suy ra

$$h = \frac{3nR\Delta T}{mg} \quad (5).$$

Giải hệ 5 phương trình trên ta được:

$$\Delta T = \frac{T}{5}\left(\sqrt{1 + \frac{5}{3}\left(\frac{\Delta p}{p}\right)^2} - 1\right). \quad \square$$

*Nhận xét.* Chúc mừng các bạn có lời giải đúng ở Hà Nội và Thanh Hóa. *(Nguyễn Xuân Quang)*

---

### Bài L2/465
Cho hệ thống như hình dưới. Thanh $MN = l$ nằm ngang, có khối lượng $m$ và có thể trượt không ma sát dọc theo hai thanh ray song song. Đầu dưới của hai ray nối với một cuộn dây có độ tự cảm $L$. Bỏ qua điện trở của mạch. Hệ thống được đặt trong một từ trường đều có vectơ cảm ứng từ $\vec{B}$ thẳng đứng hướng xuống, ở thời điểm ban đầu thanh $MN$ có vận tốc $\vec{v}_0$ như hình vẽ. Viết phương trình chuyển động của thanh $MN$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/469/figures/hinh-l2-465-a.svg' | relative_url }}" alt="Sơ đồ hệ thống thanh MN trượt trên hai thanh ray nối cuộn cảm L">
  <figcaption>Sơ đồ hệ thống bài L2/465</figcaption>
</figure>

**Lời giải.** Khi chuyển động, suất điện động cảm ứng tức thời xuất hiện trên thanh $MN$ bằng suất điện động tự cảm trên cuộn dây:

$$e = Blv = -L\frac{di}{dt} \Rightarrow di = -\frac{Bl}{L}v\,dt = -\frac{Bl}{L}\,dx.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/469/figures/hinh-l2-465-b.svg' | relative_url }}" alt="Trục tọa độ Ox, dòng điện i và lực từ F tác dụng lên thanh MN">
  <figcaption>Chọn trục tọa độ $Ox$, chiều dòng điện $i$ và lực từ $\vec{F}$</figcaption>
</figure>

Lấy tích phân hai vế ta được: $I = -\dfrac{Bl}{L}x$ $(1)$.

Lực từ tác dụng lên $MN$ là: $F = BIl$ $(2)$.

Thay $I$ từ $(1)$ vào $(2)$ ta có: $F = -\dfrac{B^2l^2}{L}x$.

Đặt $k = \dfrac{B^2l^2}{L} = \text{hằng số} \Rightarrow F = -kx$ $(3)$.

Từ $(3)$ ta suy ra thanh $MN$ dao động điều hòa với tần số góc $\omega = \sqrt{\dfrac{k}{m}} = \dfrac{Bl}{\sqrt{mL}}$.

Phương trình dao động: $x = A\sin(\omega t + \varphi)$.

Chọn trục tọa độ như hình vẽ, gốc thời gian $t = 0, x = 0$. Ta tìm được $\varphi = 0$, $A = \dfrac{v_0}{\omega} = \dfrac{v_0\sqrt{mL}}{Bl}$.

Vậy phương trình chuyển động của thanh $MN$ là:

$$x = \frac{v_0\sqrt{mL}}{Bl}\sin\left(\frac{Bl}{\sqrt{mL}}t\right). \quad \square$$

*Nhận xét.* Chúc mừng hai bạn có lời giải đúng ở Thái Bình và Hà Nội. *(Đinh Thị Thái Quỳnh)*
