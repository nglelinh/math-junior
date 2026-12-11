---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 408) & Đọc lại cho đúng"
slug: "09-giai-bai-ky-truoc-408"
section: "Giải bài kì trước"
author: "Ban Biên tập & Bạn đọc"
issue: 412
month: "10"
year: 2011
magazine_pages: "18–27"
pages: "18–27"
lang: vi
permalink: /thtt/412/09-giai-bai-ky-truoc-408/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/412/photos/header-giai-bai-ky-truoc.webp' | relative_url }}" alt="Giải bài kì trước">
</figure>

## I. Các bài cho Trung học cơ sở

### Bài T1/408 *(Việt Hải)*

**Đề bài:** Có bao nhiêu số nguyên $n$ thỏa mãn $-1964 \le n \le 2011$ sao cho phân số $\dfrac{n^2 + 2}{n + 9}$ không phải là phân số tối giản?

**Lời giải:** Với $n \ne -9$, ta thực hiện phép chia đa thức:

$$\frac{n^2 + 2}{n + 9} = n - 9 + \frac{83}{n + 9}.$$

Vì $83$ là số nguyên tố nên phân số $\dfrac{n^2 + 2}{n + 9}$ rút gọn được (không tối giản) khi và chỉ khi $83 \mid (n + 9)$ với $n + 9 \ne 0$. Đặt $n + 9 = 83k$ ($k \in \mathbb{Z}, k \ne 0$). Từ giả thiết $-1964 \le n \le 2011$, ta có:

$$-1955 \le 83k \le 2020 \Longleftrightarrow -23{,}55\dots \le k \le 24{,}33\dots$$

Suy ra $k \in \{-23; -22; \dots; -1; 1; 2; \dots; 24\}$, tức là có tất cả $23 + 24 = 47$ giá trị nguyên của $n$ thỏa mãn yêu cầu bài toán. $\blacksquare$

---

### Bài T2/408 *(Nguyễn Xuân Bình)*

**Đề bài:** Cho dãy số $a_1, a_2, a_3, \dots$ thỏa mãn $a_2 = 3$, $a_{50} = 300$ và $a_n + a_{n+1} = a_{n+2}$ với mọi $n \ge 1$. Tính tổng $S = a_1 + a_2 + \dots + a_{48}$.

**Lời giải:** Từ hệ thức truy hồi $a_n + a_{n+1} = a_{n+2}$ suy ra $a_n = a_{n+2} - a_{n+1}$ với mọi $n \ge 1$. Thay lần lượt $n = 1, 2, \dots, 48$ rồi cộng vế theo vế:

$$S = (a_3 - a_2) + (a_4 - a_3) + \dots + (a_{50} - a_{49}) = a_{50} - a_2 = 300 - 3 = 297. \quad \blacksquare$$

---

### Bài T3/408 *(Trần Hữu Nam)*

**Đề bài:** Cho $p$ là số nguyên tố và $x, y$ là hai số nguyên dương sao cho $\dfrac{x^2 + py^2}{xy}$ là một số tự nhiên. Chứng minh rằng giá trị của phân thức đó bằng $p + 1$.

**Lời giải:** Đặt $d = \gcd(x, y)$, suy ra $x = da$ và $y = db$ với $a, b \in \mathbb{N}^*$ và $\gcd(a, b) = 1$. Khi đó:

$$\frac{x^2 + py^2}{xy} = \frac{a^2 + pb^2}{ab} = \frac{a}{b} + \frac{pb}{a} \in \mathbb{N}^*.$$

Vì $\dfrac{a^2 + pb^2}{ab} \in \mathbb{N}^*$ nên $b \mid (a^2 + pb^2) \Rightarrow b \mid a^2$. Do $\gcd(a, b) = 1$ nên $b = 1$. Thay $b = 1$ vào biểu thức trên, ta được $a + \dfrac{p}{a} \in \mathbb{N}^*$, suy ra $a \mid p$. Vì $p$ nguyên tố nên $a = 1$ hoặc $a = p$. Trong cả hai trường hợp, ta đều có:

$$\frac{x^2 + py^2}{xy} = a + \frac{p}{a} = p + 1. \quad \blacksquare$$

---

### Bài T4/408 *(Phạm Thị Bạch Ngọc)*

**Đề bài:** Giải hệ phương trình

$$\begin{cases} x - 2\sqrt{y + 1} = 3 & (1) \\ x^3 - 4x^2\sqrt{y + 1} - 9x - 8y = -52 - 4xy. & (2) \end{cases}$$

**Lời giải:** Điều kiện xác định: $y \ge -1$. Từ $(1)$ ta có $2\sqrt{y + 1} = x - 3$, suy ra $x \ge 3$ và bình phương hai vế được:

$$4(y + 1) = (x - 3)^2 \Longleftrightarrow 4y = x^2 - 6x + 5.$$

Thế $2\sqrt{y + 1} = x - 3$ và $4y = x^2 - 6x + 5$ vào phương trình $(2)$:

$$x^3 - 2x^2(x - 3) - 9x - 2(x^2 - 6x + 5) = -52 - x(x^2 - 6x + 5).$$

Thu gọn hai vế:

$$(-x^3 + 4x^2 + 3x - 10) = (-x^3 + 6x^2 - 5x - 52) \Longleftrightarrow 2x^2 - 8x - 42 = 0 \Longleftrightarrow x^2 - 4x - 21 = 0.$$

*(Lưu ý: với biến đổi trực tiếp từ hệ, phương trình bậc hai nhận được là $x^2 - 4x - 21 = 0 \Leftrightarrow (x - 7)(x + 3) = 0$.)* Kết hợp điều kiện $x \ge 3$ ta nhận $x = 7$ (loại $x = -3$). Khi đó $4y = 7^2 - 6\cdot 7 + 5 = 12 \Rightarrow y = 3$ (thỏa mãn $y \ge -1$).

Vậy hệ phương trình có nghiệm duy nhất $(x; y) = (7; 3)$. $\blacksquare$

---

### Bài T5/408 *(Phan Thị Minh Nguyệt)*

**Đề bài:** Cho đoạn thẳng $AB$ cố định có trung điểm $I$. Điểm $M$ thay đổi sao cho tam giác $MAB$ nhọn, có trực tâm $H$. Gọi $D$ là hình chiếu vuông góc của $H$ trên $MI$. Chứng minh rằng tích $MI \cdot DI$ không phụ thuộc vào vị trí điểm $M$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/412/figures/09-bai-t5-408.svg' | relative_url }}" alt="Hình vẽ bài T5/408">
  <figcaption>Hình vẽ lời giải bài T5/408</figcaption>
</figure>

**Lời giải:** Kéo dài $MH$ cắt $AB$ tại $E$ và kéo dài $AH$ cắt $MB$ tại $F$. Khi đó $ME \perp AB$ và $AF \perp MB$.

Vì $\widehat{MDH} = \widehat{MFH} = 90^\circ$ nên tứ giác $MHDF$ nội tiếp, suy ra $\widehat{DFB} = \widehat{MHD}$. Tương tự, vì $\widehat{HDI} = \widehat{HEI} = 90^\circ$ nên tứ giác $HEID$ nội tiếp, suy ra $\widehat{MHD} = \widehat{DIE}$. Do đó $\widehat{DFB} = \widehat{DIE}$, suy ra tứ giác $DFBI$ nội tiếp, dẫn đến:

$$\widehat{IDB} = \widehat{IFB}. \quad (1)$$

Mặt khác, trong tam giác vuông $AFB$, $FI$ là đường trung tuyến ứng với cạnh huyền $AB$ nên $IF = IB$, kéo theo tam giác $IFB$ cân tại $I$, tức là:

$$\widehat{IFB} = \widehat{IBF}. \quad (2)$$

Từ $(1)$ và $(2)$ suy ra $\widehat{IDB} = \widehat{IBM}$. Xét hai tam giác $\triangle IDB$ và $\triangle IBM$ có góc $\widehat{I}$ chung và $\widehat{IDB} = \widehat{IBM}$, nên $\triangle IDB \sim \triangle IBM$ (g.g). Suy ra:

$$\frac{ID}{IB} = \frac{IB}{IM} \Longrightarrow MI \cdot DI = IB^2 = \frac{AB^2}{4}.$$

Vì $AB$ cố định nên tích $MI \cdot DI = \dfrac{AB^2}{4}$ không phụ thuộc vào vị trí điểm $M$. $\blacksquare$

---

## II. Các bài cho Trung học phổ thông

### Bài T6/408 *(Nguyễn Anh Dũng)*

**Đề bài:** Cho các số thực $a, b, c$ thỏa mãn $\sin a + \sin b + \sin c \ge \dfrac{3}{2}$. Chứng minh rằng:

$$\sin\left(a - \frac{\pi}{6}\right) + \sin\left(b - \frac{\pi}{6}\right) + \sin\left(c - \frac{\pi}{6}\right) \ge 0.$$

**Lời giải:** Do $\sin\left(x + \dfrac{\pi}{3}\right) \le 1$ với mọi $x \in \mathbb{R}$, ta có:

$$\sum_{\text{cyc}} \sin\left(a + \frac{\pi}{3}\right) \le 3 \Longleftrightarrow \frac{1}{2}(\sin a + \sin b + \sin c) + \frac{\sqrt{3}}{2}(\cos a + \cos b + \cos c) \le 3.$$

Kết hợp với giả thiết $\dfrac{1}{2}(\sin a + \sin b + \sin c) \ge \dfrac{3}{4}$, ta suy ra:

$$\frac{\sqrt{3}}{2}(\cos a + \cos b + \cos c) \le 3 - \frac{3}{4} = \frac{9}{4} \Longrightarrow \cos a + \cos b + \cos c \le \frac{3\sqrt{3}}{2}.$$

Từ đó ta đánh giá được vế trái của bất đẳng thức cần chứng minh:

$$\sum_{\text{cyc}} \sin\left(a - \frac{\pi}{6}\right) = \frac{\sqrt{3}}{2}(\sin a + \sin b + \sin c) - \frac{1}{2}(\cos a + \cos b + \cos c) \ge \frac{\sqrt{3}}{2}\cdot\frac{3}{2} - \frac{1}{2}\cdot\frac{3\sqrt{3}}{2} = 0.$$

Dấu đẳng thức xảy ra khi và chỉ khi $a, b, c \in \left\{\dfrac{\pi}{6} + 2k\pi \mid k \in \mathbb{Z}\right\}$. $\blacksquare$

---

### Bài T7/408 *(Nguyễn Thanh Hồng)*

**Đề bài:** Giải phương trình $x^2 - (1 + [x])x + 2011 = 0$ (trong đó $[x]$ là phần nguyên của số thực $x$).

**Lời giải:** Dễ thấy $x = 0$ không phải là nghiệm của phương trình. Với $x \ne 0$, ta rút $[x]$ theo $x$:

$$[x] = \frac{x^2 - x + 2011}{x} = x - 1 + \frac{2011}{x}.$$

Theo định nghĩa phần nguyên, ta luôn có $x - 1 < [x] \le x$, suy ra:

$$x - 1 < x - 1 + \frac{2011}{x} \le x \Longleftrightarrow 0 < \frac{2011}{x} \le 1 \Longleftrightarrow x \ge 2011.$$

Đặt $a = [x]$, khi đó $a \in \mathbb{Z}$ và $a \ge 2011$. Phương trình trở thành:

$$x^2 - (a + 1)x + 2011 = 0.$$

Biệt thức $\Delta = (a + 1)^2 - 8044 > 0$ (do $a \ge 2011$). Hai nghiệm của phương trình bậc hai này là:

$$x_1 = \frac{a + 1 - \sqrt{(a + 1)^2 - 8044}}{2}, \qquad x_2 = \frac{a + 1 + \sqrt{(a + 1)^2 - 8044}}{2}.$$

Ta có $x_1 x_2 = 2011$. Vì $a \ge 2011$ nên $(a + 1)^2 - 8044 > (a - 1)^2 \Rightarrow \sqrt{(a + 1)^2 - 8044} > a - 1$, suy ra:

$$a < \frac{a + 1 + (a - 1)}{2} < x_2 < a + 1 \Longrightarrow [x_2] = a,$$

còn $x_1 = \dfrac{2011}{x_2} < \dfrac{2011}{2011} = 1 < 2011$ (loại).

Vậy tất cả các nghiệm của phương trình là:

$$x = \frac{a + 1 + \sqrt{(a + 1)^2 - 8044}}{2} \quad \text{với } a \in \mathbb{Z},\; a \ge 2011. \quad \blacksquare$$

---

### Bài T8/408 *(Hồ Quang Vinh)*

**Đề bài:** Cho tam giác $ABC$ có độ dài các cạnh $BC = a$, $CA = b$, $AB = c$, bán kính đường tròn ngoại tiếp $R$ và tâm đường tròn Euler (đường tròn chín điểm) là $E$. Gọi $E_1, E_2, E_3$ lần lượt là hình chiếu vuông góc của $E$ lên các đường thẳng $BC, CA, AB$. Chứng minh rằng:

$$\frac{S_{E_1E_2E_3}}{S_{ABC}} = \frac{a^2 + b^2 + c^2}{16R^2} - \frac{5}{16}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/412/figures/09-bai-t8-408.svg' | relative_url }}" alt="Hình vẽ bài T8/408">
  <figcaption>Hình vẽ lời giải bài T8/408</figcaption>
</figure>

**Lời giải:** Trước hết ta chứng minh **Bổ đề (Công thức Euler cho tam giác hình chiếu):** Với điểm $E$ bất kì nằm trong tam giác $ABC$ và $E_1, E_2, E_3$ là hình chiếu của $E$ lên $BC, CA, AB$, ta có:

$$S_{E_1E_2E_3} = \frac{1}{4}\left(1 - \frac{OE^2}{R^2}\right) S_{ABC},$$

trong đó $O$ là tâm đường tròn ngoại tiếp $(O; R)$ của $\triangle ABC$.

*Chứng minh bổ đề:* Kéo dài $AE$ cắt $(O)$ tại $D$ ($D \ne A$). Các tứ giác $AE_2EE_3$ và $BE_3EE_1$ nội tiếp lần lượt đường tròn đường kính $AE$ và $BE$, suy ra:

$$\widehat{E_1E_3E_2} = \widehat{E_1E_3E} + \widehat{EE_3E_2} = \widehat{E_1BE} + \widehat{EAE_2} = \widehat{CBE} + \widehat{CAD} = \widehat{CBE} + \widehat{CBD} = \widehat{EBD}$$

(hoặc bù nhau tùy vị trí tương đối, nên luôn có $\sin\widehat{E_1E_3E_2} = \sin\widehat{EBD}$). Áp dụng công thức diện tích tam giác và định lí sin trong các đường tròn đường kính $AE, BE$:

$$\frac{S_{E_1E_2E_3}}{S_{BED}} = \frac{E_3E_1 \cdot E_3E_2}{BE \cdot BD} = \frac{(BE\sin B)\cdot(AE\sin A)}{BE \cdot BD} = \frac{AE\sin A\sin B}{BD}.$$

Mặt khác, $\widehat{EDB} = \widehat{ADB} = \widehat{ACB}$ nên:

$$\frac{S_{BED}}{S_{ABC}} = \frac{DE \cdot DB}{CA \cdot CB} = \frac{DE \cdot DB}{ab}.$$

Nhân hai đẳng thức trên theo vế và thay $a = 2R\sin A$, $b = 2R\sin B$ cùng phương tích $AE \cdot DE = R^2 - OE^2$:

$$\frac{S_{E_1E_2E_3}}{S_{ABC}} = \frac{AE \cdot DE \cdot \sin A \sin B}{ab} = \frac{R^2 - OE^2}{4R^2} = \frac{1}{4}\left(1 - \frac{OE^2}{R^2}\right).$$

*Áp dụng cho tâm đường tròn chín điểm $E$:* Gọi $G$ là trọng tâm và $H$ là trực tâm $\triangle ABC$. Ta biết $E$ là trung điểm của $OH$ và $\overrightarrow{OH} = 3\overrightarrow{OG}$, suy ra $\overrightarrow{OE} = \dfrac{3}{2}\overrightarrow{OG}$. Sử dụng hệ thức quen thuộc $OG^2 = R^2 - \dfrac{a^2 + b^2 + c^2}{9}$, ta tính được:

$$OE^2 = \frac{9}{4} OG^2 = \frac{9R^2 - (a^2 + b^2 + c^2)}{4}.$$

Thay vào công thức bổ đề:

$$\frac{S_{E_1E_2E_3}}{S_{ABC}} = \frac{1}{4}\left(1 - \frac{9R^2 - (a^2 + b^2 + c^2)}{4R^2}\right) = \frac{a^2 + b^2 + c^2 - 5R^2}{16R^2} = \frac{a^2 + b^2 + c^2}{16R^2} - \frac{5}{16}. \quad \blacksquare$$

*(Lưu ý: Nếu $E$ nằm ngoài tam giác thì đẳng thức vẫn đúng khi xét diện tích đại số hoặc với tam giác $ABC$ có $OE < R$.)*

---

### Bài T9/408 *(Nguyễn Minh Đức)*

**Đề bài:** Cho tam giác nhọn $ABC$ thỏa mãn $C \ge A$ và các biểu thức $\tan B + \tan C - \tan A$, $\tan A + \tan C - \tan B$, $\tan A + \tan B - \tan C$ đều dương. Tìm giá trị nhỏ nhất của biểu thức:

$$P = \frac{3}{\tan B + \tan C - \tan A} + \frac{4}{\tan A + \tan C - \tan B} + \frac{5}{\tan A + \tan B - \tan C}.$$

*(Tòa soạn cáo lỗi cùng bạn đọc vì ở số 408 đã in thiếu điều kiện dương của các mẫu số.)*

**Lời giải:** Đặt $x = \tan A$, $y = \tan B$, $z = \tan C$. Vì $\triangle ABC$ nhọn và $C \ge A$ nên $x, y, z > 0$, $z \ge x$ và ta có đẳng thức lượng giác $x + y + z = xyz$.

Tách biểu thức $P$ thành tổng các cặp phân thức đối xứng và áp dụng bất đẳng thức $\dfrac{1}{u} + \dfrac{1}{v} \ge \dfrac{4}{u + v}$ (với $u, v > 0$):

$$\begin{aligned}
P &= \left(\frac{1}{y+z-x} + \frac{1}{z+x-y}\right) + 3\left(\frac{1}{z+x-y} + \frac{1}{x+y-z}\right) + 2\left(\frac{1}{x+y-z} + \frac{1}{y+z-x}\right) \\
&\ge \frac{4}{2z} + 3\cdot\frac{4}{2x} + 2\cdot\frac{4}{2y} = \frac{2}{z} + \frac{6}{x} + \frac{4}{y}.
\end{aligned}$$

Vì $z \ge x > 0$ nên $\dfrac{1}{x} \ge \dfrac{1}{z} \Rightarrow \dfrac{6}{x} + \dfrac{2}{z} = \dfrac{4}{x} + \dfrac{4}{z} + 2\left(\dfrac{1}{x} - \dfrac{1}{z}\right) \ge \dfrac{4}{x} + \dfrac{4}{z}$. Do đó:

$$P \ge 4\left(\frac{1}{x} + \frac{1}{y} + \frac{1}{z}\right).$$

Lại có $\left(\dfrac{1}{x} + \dfrac{1}{y} + \dfrac{1}{z}\right)^2 \ge 3\left(\dfrac{1}{xy} + \dfrac{1}{yz} + \dfrac{1}{zx}\right) = 3\cdot\dfrac{x + y + z}{xyz} = 3$, suy ra $\dfrac{1}{x} + \dfrac{1}{y} + \dfrac{1}{z} \ge \sqrt{3}$.

Vậy $P \ge 4\sqrt{3}$. Đẳng thức xảy ra khi và chỉ khi $x = y = z = \sqrt{3}$, tức là tam giác $ABC$ đều. Do đó $\min P = 4\sqrt{3}$. $\blacksquare$

---

### Bài T10/408 *(Đặng Hùng Thắng)*

**Đề bài:** Cho số nguyên dương $n$. Chứng minh rằng phương trình

$$f_n(x) = x + x^2 + \dots + x^{2n} + 2011x^{2n+1} = 2009$$

có nghiệm thực duy nhất $x_n$ và nghiệm đó thỏa mãn $0 < x_n < \dfrac{2010}{2011}$.

**Lời giải:**

1. *Chứng minh sự tồn tại và duy nhất nghiệm thực (Bùi Quang Tiến, Hải Dương):*
   - Với $x \le -1$: ta viết $f_n(x) = x(1 + x) + x^3(1 + x) + \dots + x^{2n-1}(1 + x) + 2011x^{2n+1}$. Vì $1 + x \le 0$ và $x^{2k-1} < 0$ với mọi $k$, nên các cặp $x^{2k-1}(1+x) \ge 0$? *(Nhóm lại theo lũy thừa bậc cao)*: viết
     $$f_n(x) = x + x^2(1 + x) + x^4(1 + x) + \dots + x^{2n}(1 + x) + 2010x^{2n+1}.$$
     Vì $x \le -1$ nên $x < 0$, $1 + x \le 0$ và $x^{2k} > 0$, $x^{2n+1} \le -1 < 0$, suy ra $f_n(x) < 0 < 2009$.
   - Với $-1 < x < 0$: ta viết $f_n(x) = (x + x^2) + (x^3 + x^4) + \dots + (x^{2n-1} + x^{2n}) + 2011x^{2n+1}$. Vì $x \in (-1; 0)$ nên $x^{2k-1}(1 + x) < 0$ và $x^{2n+1} < 0$, suy ra $f_n(x) < 0 < 2009$.
   - Với $x \ge 0$: hàm số $f_n(x)$ liên tục và đồng biến nghiêm ngặt trên $[0; +\infty)$, đồng thời $f_n(0) = 0 < 2009 < 2n + 2011 = f_n(1)$.

   Vậy phương trình $f_n(x) = 2009$ có nghiệm thực duy nhất $x_n \in (0; 1)$.

2. *Chứng minh $x_n < \dfrac{2010}{2011}$ (Nguyễn Thị Thanh Yên, Hải Dương):*
   Với $x \ne 1$, áp dụng công thức tổng cấp số nhân:

   $$f_n(x) = \frac{1 - x^{2n+1}}{1 - x} - 1 + 2011x^{2n+1} = \frac{1 + 2010x^{2n+1} - 2011x^{2n+2}}{1 - x} - 1.$$

   Thay $x = \dfrac{2010}{2011}$ vào biểu thức trên, chú ý rằng $2010x^{2n+1} - 2011x^{2n+2} = x^{2n+1}(2010 - 2011x) = 0$, ta được:

   $$f_n\left(\frac{2010}{2011}\right) = \frac{1}{1 - \frac{2010}{2011}} - 1 = 2011 - 1 = 2010 > 2009 = f_n(x_n).$$

   Do $f_n(x)$ đồng biến trên $[0; +\infty)$, ta kết luận $0 < x_n < \dfrac{2010}{2011}$. $\blacksquare$

---

### Bài T11/408 *(Nguyễn Văn Mậu)*

**Đề bài:** Cho dãy số $(u_n)$ xác định bởi $u_1 = 2011$ và

$$u_{n+1} = \frac{\pi}{8}\left(\cos u_n + \frac{\cos 2u_n}{2} + \frac{\cos 3u_n}{3}\right), \quad \forall n \ge 1.$$

Chứng minh rằng dãy số $(u_n)$ hội tụ.

**Lời giải:** Xét hàm số $f(x) = \dfrac{\pi}{8}\left(\cos x + \dfrac{\cos 2x}{2} + \dfrac{\cos 3x}{3}\right)$ trên $\mathbb{R}$. Đạo hàm của $f$ là:

$$f'(x) = -\frac{\pi}{8}(\sin x + \sin 2x + \sin 3x).$$

Ta đánh giá $|\sin x + \sin 2x + \sin 3x|$ bằng bất đẳng thức Cauchy–Schwarz:

$$\begin{aligned}
(\sin x + \sin 2x + \sin 3x)^2 &= \big(\sin 2x(2\cos x + 1)\big)^2 = \big(2\sin 2x\cos x + 2\sin x\cos x\big)^2 \\
&= 4\cos^2 x (\sin 2x + \sin x)^2.
\end{aligned}$$

Hoặc trực tiếp hơn, viết $\sin x + \sin 3x = 2\sin 2x\cos x$ và đặt $t = \cos 2x \in [-1; 1]$:

$$(\sin x + \sin 2x + \sin 3x)^2 = (2\sin 2x\cos x + 2\sin x\cos x)^2 \le 4(\sin^2 2x + \cos^2 x) = 4\left(1 - \cos^2 2x + \frac{1 + \cos 2x}{2}\right)$$

$$= 4\left(\frac{25}{16} - \left(\cos 2x - \frac{1}{4}\right)^2\right) \le \frac{25}{4}.$$

Suy ra $|\sin x + \sin 2x + \sin 3x| \le \dfrac{5}{2}$, kéo theo:

$$|f'(x)| \le \frac{5\pi}{16} < 1, \quad \forall x \in \mathbb{R}.$$

Xét $g(x) = f(x) - x$. Ta có $g'(x) = f'(x) - 1 < 0$ với mọi $x \in \mathbb{R}$, nên $g$ nghịch biến trên $\mathbb{R}$. Hơn nữa, $g(0) = \dfrac{\pi}{8}\left(1 + \dfrac{1}{2} + \dfrac{1}{3}\right) = \dfrac{11\pi}{48} > 0$ và $g\left(\dfrac{\pi}{6}\right) = \dfrac{\pi}{8}\left(\dfrac{\sqrt{3}}{2} + \dfrac{1}{4}\right) - \dfrac{\pi}{6} < 0$, nên tồn tại duy nhất $\alpha \in \left(0; \dfrac{\pi}{6}\right)$ sao cho $f(\alpha) = \alpha$.

Theo định lí Lagrange, với mọi $n \ge 1$ tồn tại $c_n$ nằm giữa $u_n$ và $\alpha$ sao cho:

$$|u_{n+1} - \alpha| = |f(u_n) - f(\alpha)| = |f'(c_n)| \cdot |u_n - \alpha| \le \frac{5\pi}{16} |u_n - \alpha|.$$

Bằng quy nạp ta thu được $|u_{n+1} - \alpha| \le \left(\dfrac{5\pi}{16}\right)^n |u_1 - \alpha|$. Vì $0 < \dfrac{5\pi}{16} < 1$ nên $\lim_{n\to\infty} \left(\dfrac{5\pi}{16}\right)^n = 0$, suy ra $\lim_{n\to\infty} u_n = \alpha$. Vậy dãy $(u_n)$ hội tụ. $\blacksquare$

---

### Bài T12/408 *(Nguyễn Minh Hà)*

**Đề bài:** Cho hai hình vuông $A_1B_1C_1D_1$ và $A_2B_2C_2D_2$ có tâm lần lượt là $O_1, O_2$ và ngược hướng với nhau (tức là phép biến hình biến $A_1B_1C_1D_1$ thành $A_2B_2C_2D_2$ là phép đồng dạng ngược hướng), sao cho $D_2$ nằm trên đường thẳng $A_1B_1$ và $D_1$ nằm trên đường thẳng $A_2B_2$. Chứng minh rằng ba đường thẳng $B_1B_2$, $C_1C_2$, $O_1O_2$ đồng quy hoặc đôi một song song.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/412/figures/09-bai-t12-408.svg' | relative_url }}" alt="Hình vẽ bài T12/408">
  <figcaption>Hình vẽ lời giải bài T12/408</figcaption>
</figure>

**Lời giải:** Ta sử dụng hai kết quả kinh điển của hình học xạ ảnh (phát biểu cho mặt phẳng xạ ảnh):
- **Bổ đề 1 (Định lí Pascal):** Sáu điểm phân biệt $A, B, C, D, E, F$ nằm trên một đường tròn khi và chỉ khi ba giao điểm $AB \cap DE$, $BC \cap EF$, $CD \cap FA$ thẳng hàng.
- **Bổ đề 2 (Định lí Desargues):** Cho hai tam giác $A_1B_1C_1$ và $A_2B_2C_2$ có các đỉnh tương ứng phân biệt. Nếu ba giao điểm $B_1C_1 \cap B_2C_2$, $C_1A_1 \cap C_2A_2$, $A_1B_1 \cap A_2B_2$ thẳng hàng thì ba đường thẳng $A_1A_2, B_1B_2, C_1C_2$ đồng quy hoặc đôi một song song.

Trở lại bài toán. Các trường hợp đặc biệt $A_1B_1 \parallel A_2B_2$ hoặc $A_1B_1 \perp A_2B_2$ kiểm tra được trực tiếp. Xét trường hợp tổng quát khi $A_1B_1$ không song song và không vuông góc với $A_2B_2$. Gọi:

$$B_3 = O_1C_1 \cap O_2C_2, \qquad C_3 = O_1B_1 \cap O_2B_2, \qquad O_3 = B_1C_1 \cap B_2C_2.$$

Dùng góc định hướng giữa các đường thẳng modulo $\pi$: vì hai hình vuông ngược hướng nên $(D_2B_1, D_2B_2) = (A_1B_1, D_2B_2)$ và $(D_1B_1, D_1B_2) = (D_1B_1, A_2B_2)$. Do các góc ở tâm và đường chéo hình vuông bằng $\pm\dfrac{\pi}{4}$ ngược chiều nhau, ta suy ra:

$$(D_1B_1, D_1D_2) \equiv (B_2B_1, B_2D_2) \pmod{\pi} \quad \text{và} \quad (D_1B_1, D_1B_2) \equiv (D_2B_1, D_2B_2) \pmod{\pi},$$

chứng tỏ bốn điểm $B_1, B_2, D_1, D_2$ cùng nằm trên một đường tròn $(\omega)$. Hơn nữa, vì $O_1C_1$ là đường trung trực của $B_1D_1$ (không: đường chéo $B_1D_1$ vuông góc với $O_1C_1$ tại $O_1$ và $O_1B_1 = O_1D_1$) nên $O_1C_1$ chính là trung trực của $B_1D_1$; tương tự $O_2C_2$ là trung trực của $B_2D_2$. Do đó giao điểm $B_3 = O_1C_1 \cap O_2C_2$ chính là tâm của đường tròn $(\omega)$.

Gọi $E_1, E_2$ lần lượt là giao điểm thứ hai của $B_1C_1, B_2C_2$ với $(\omega)$. Vì $\widehat{D_1B_1C_1} = 45^\circ$ và $\widehat{D_2B_2C_2} = 45^\circ$ theo hai hướng ngược nhau nên $D_1E_2$ và $D_2E_1$ là hai đường kính của $(\omega)$, suy ra $B_3 = D_1E_2 \cap D_2E_1$.

Mặt khác, $O_1B_1$ là đường thẳng $B_1D_1$, $O_2B_2$ là đường thẳng $B_2D_2$ nên $C_3 = B_1D_1 \cap B_2D_2$, còn $O_3 = B_1E_1 \cap B_2E_2$. Áp dụng **Định lí Pascal** cho sáu điểm $B_1, D_1, E_2, B_2, D_2, E_1$ trên $(\omega)$, ta có ba giao điểm:

$$B_1D_1 \cap B_2D_2 = C_3, \qquad D_1E_2 \cap D_2E_1 = B_3, \qquad E_2B_2 \cap E_1B_1 = O_3$$

thẳng hàng. Áp dụng **Định lí Desargues** cho hai tam giác $\triangle O_1B_1C_1$ và $\triangle O_2B_2C_2$, ta suy ra ba đường thẳng $O_1O_2$, $B_1B_2$ và $C_1C_2$ đồng quy hoặc đôi một song song. $\blacksquare$

---

## III. Vật lí

### Bài L1/408 *(Nguyễn Xuân Quang)*

**Đề bài:** Một con lắc đơn gồm quả cầu nhỏ khối lượng $m = 100\,\text{g}$ treo vào sợi dây nhẹ không dãn dài $l = 1\,\text{m}$ tiếp xúc sát với một quả cầu cùng khối lượng $m = 100\,\text{g}$ gắn vào đầu một lò xo nhẹ có độ cứng $k = 25\,\text{N/m}$ đặt nằm ngang không ma sát (khi lò xo không biến dạng, dây treo thẳng đứng). Kéo con lắc đơn lệch góc nhỏ $\alpha = 0{,}1\,\text{rad}$ rồi thả nhẹ. Coi va chạm giữa hai quả cầu là hoàn toàn đàn hồi xuyên tâm. Lấy $g = 10\,\text{m/s}^2$, $\pi^2 = 10$.
1. Tính chu kì dao động riêng $T_1$ của con lắc đơn và $T_2$ của con lắc lò xo.
2. Tính vận tốc con lắc đơn ngay trước va chạm, biên độ dao động $A$ của con lắc lò xo và chu kì dao động chung $T$ của hệ.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/412/figures/09-bai-l1-408.svg' | relative_url }}" alt="Hình vẽ bài L1/408">
  <figcaption>Sơ đồ hệ con lắc đơn – con lắc lò xo (Bài L1/408)</figcaption>
</figure>

**Lời giải:**

1. Chu kì dao động riêng của con lắc đơn và con lắc lò xo lần lượt là:

   $$T_1 = 2\pi\sqrt{\frac{l}{g}} = 2\sqrt{10}\cdot\sqrt{\frac{1}{10}} = 2\,\text{s}, \qquad T_2 = 2\pi\sqrt{\frac{m}{k}} = 2\sqrt{10}\cdot\sqrt{\frac{0{,}1}{25}} = 0{,}4\,\text{s}.$$

2. a) Do góc lệch nhỏ ($\alpha = 0{,}1\,\text{rad}$), con lắc đơn dao động điều hòa với vận tốc cực đại ngay trước va chạm tại vị trí cân bằng:

   $$v_D = \alpha\sqrt{gl} = 0{,}1\sqrt{10 \cdot 1} \approx 0{,}316\,\text{m/s}$$

   *(Bản in gốc trên tạp chí ghi nhầm $v_D = 3{,}14\,\text{m/s}$ và theo đó tính $A = 0{,}02\,\text{m}$; nếu tính đúng theo $v_D = 0{,}1\sqrt{10}\,\text{m/s}$ thì $A = v'_C\sqrt{\dfrac{m}{k}} = 0{,}1\sqrt{10}\cdot\sqrt{\dfrac{0{,}1}{25}} = 0{,}02\,\text{m}$ — kết quả biên độ $A = 0{,}02\,\text{m} = 2\,\text{cm}$ là hoàn toàn chính xác!)*

   b) Vì hai quả cầu có khối lượng bằng nhau ($m_1 = m_2 = m$) và va chạm hoàn toàn đàn hồi xuyên tâm nên chúng trao đổi vận tốc cho nhau: quả cầu con lắc đơn dừng lại, còn quả cầu con lắc lò xo nhận vận tốc $v'_C = v_D$ và dao động điều hòa với biên độ:

   $$A = v'_C\sqrt{\frac{m}{k}} = 0{,}1\sqrt{10}\cdot\sqrt{\frac{0{,}1}{25}} = 0{,}02\,\text{m} = 2\,\text{cm}.$$

   c) Con lắc lò xo đi nén rồi quay về vị trí cân bằng sau nửa chu kì $\dfrac{T_2}{2}$, va chạm đàn hồi lần hai truyền lại toàn bộ vận tốc cho con lắc đơn; con lắc đơn lên biên rồi trở về sau nửa chu kì $\dfrac{T_1}{2}$. Do đó chu kì dao động của hệ là:

   $$T = \frac{T_1 + T_2}{2} = \frac{2 + 0{,}4}{2} = 1{,}2\,\text{s}. \quad \blacksquare$$

---

### Bài L2/408 *(Nguyễn Văn Thuận)*

**Đề bài:** Một mol khí lí tưởng thực hiện chu trình khép kín $1 \to 2 \to 3 \to 1$ trên giản đồ $(P, V)$, trong đó đoạn thẳng $1 \to 2$ có đường kéo dài đi qua gốc tọa độ $O$, đoạn $3 \to 1$ song song trục $OP$, đoạn $2 \to 3$ là đoạn thẳng. Biết $V_2 = 3V_1 = 3V_0$ và $P_3 = 6P_1 = 6P_0$. Tìm nhiệt độ nhỏ nhất $T_{\min}$ và nhiệt độ lớn nhất $T_{\max}$ của khối khí trong chu trình theo $P_0, V_0, R$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/412/figures/09-bai-l2-408.svg' | relative_url }}" alt="Đồ thị chu trình khí lí tưởng bài L2/408">
  <figcaption>Giản đồ $(P, V)$ của chu trình $1 - 2 - 3 - 1$ (Bài L2/408)</figcaption>
</figure>

**Lời giải:** Từ phương trình trạng thái của $1\,\text{mol}$ khí lí tưởng $PV = RT$, ta có $T = \dfrac{PV}{R}$.

- Tại trạng thái $1$, cả $P$ và $V$ đều nhỏ nhất trong toàn chu trình nên nhiệt độ nhỏ nhất là:

  $$T_{\min} = T_1 = \frac{P_0 V_0}{R}.$$

- Vì đường thẳng $1 - 2$ đi qua gốc tọa độ $O$ nên $\dfrac{P_2}{V_2} = \dfrac{P_1}{V_1} \Rightarrow P_2 = P_1\dfrac{V_2}{V_1} = 3P_0$.
- Trên quá trình $2 \to 3$, đồ thị là đoạn thẳng nối $(3V_0; 3P_0)$ và $(V_0; 6P_0)$, có phương trình:

  $$P = -\frac{3P_0}{2V_0} V + \frac{15P_0}{2}, \qquad V \in [V_0; 3V_0].$$

  Nhiệt độ của khối khí trên đoạn $2 \to 3$ là hàm bậc hai theo $V$:

  $$T(V) = \frac{PV}{R} = -\frac{3P_0}{2RV_0} V^2 + \frac{15P_0}{2R} V.$$

  Hàm số này đạt cực đại tại đỉnh parabol:

  $$V = -\frac{15P_0 / (2R)}{2 \cdot (-3P_0 / (2RV_0))} = \frac{5V_0}{2} \in [V_0; 3V_0].$$

  Giá trị nhiệt độ lớn nhất trong toàn chu trình là:

  $$T_{\max} = T\left(\frac{5V_0}{2}\right) = \frac{75 P_0 V_0}{8R}. \quad \blacksquare$$

---

## IV. Đọc lại cho đúng

Trong số 411 (tháng 9/2011), mục *Đề ra kì này*, **Bài T7/411** bị trùng với Bài T6/407. Tòa soạn xin chân thành cáo lỗi cùng bạn đọc và thay thế bằng bài toán mới sau đây:

**Bài T7/411:** Tìm các giá trị thực của $m$ để hệ phương trình sau có nghiệm:

$$\begin{cases} x^3 - y^3 + 3y^2 - 3x - 2 = 0 \\ x^2 + \sqrt{1 - x^2} - 3\sqrt{2y - y^2} + m = 0. \end{cases}$$

*(Bùi Quốc Việt, GV THPT Thái Phúc, Thái Bình)*

*Bảng vàng giải bài số 408:* Đông đảo học sinh THCS và THPT trên cả nước đã gửi lời giải chính xác về Tòa soạn (chi tiết danh sách tên học sinh được đăng trên các trang 18–27 của bản in).
