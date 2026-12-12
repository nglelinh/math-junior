---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 427)"
slug: "11-giai-bai-ky-truoc-427"
section: "Giải bài kì trước"
author: "Ban Biên tập & Cộng tác viên"
issue: 431
month: "05"
year: 2013
magazine_pages: "18–27"
pages: "18–27"
lang: vi
permalink: /thtt/431/11-giai-bai-ky-truoc-427/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/431/photos/header-giai-bai.webp' | relative_url }}" alt="Giải bài kì trước">
</figure>

### Bài T1/427

*Cho $a = 123456789$. Hãy so sánh $2012^{9^{9^a}}$ và $2013^{a^{a^9}}$.* *(Bản in phần đề ghi $2012^{a^{a^9}}$, trong lời giải so sánh $2013^{a^{a^9}} < 2012^{9^{9^a}}$.)*

**Lời giải.** Ta có

$$9^9 = 9 \cdot 9^8 > 9 \cdot 80^4 > 9 \cdot 60^2 \cdot 10^4 > 9 \cdot 3600 \cdot 10^4 > 27 \cdot 10^7 > a,$$

suy ra $a^9 < (9^9)^9 = 9^{81}$ và $a^{a^9} < a^{9^{81}} < (9^9)^{9^{81}} = 9^{9 \cdot 9^{81}} = 9^{9^{82}}$. Từ đó

$$2013^{a^{a^9}} < 2013^{9^{9^{82}}} < 2012^{9 \cdot 9^{9^{82}}} = 2012^{9^{9^{82}+1}} < 2012^{9^{9^{83}}} < 2012^{9^{9^a}}.$$

Vậy $2012^{9^{9^a}} > 2013^{a^{a^9}}$. $\blacksquare$

*Nhận xét:* Nhiều bạn nhầm $k^{m^n} = k^{mn}$; công thức đúng là $(k^m)^n = k^{mn}$, $k^{m^n} = k^{(m^n)}$ và $k^{m \cdot m^n} = k^{m^{n+1}}$. *(Việt Hải — cùng danh sách học sinh Vĩnh Phúc giải đúng.)*

### Bài T2/427

*Cho tam giác $ABC$ ($AB < AC$) với hai đường cao $BD, CE$. Đặt $AB = c$, $AC = b$, $BD = h_b$, $CE = h_c$. Chứng minh rằng $c^n + h_c^n < b^n + h_b^n$ với mọi $n \in \mathbb{N}^*$.*

**Lời giải.**
- **Trường hợp $\widehat{BAC} \ne 90^\circ$:** Vì $c h_c = b h_b = 2S_{ABC}$ nên $\dfrac{c}{b} = \dfrac{h_b}{h_c} \implies \left(\dfrac{c}{b}\right)^n = \left(\dfrac{h_b}{h_c}\right)^n$ với mọi $n \in \mathbb{N}^*$. Do $b > h_c$ nên $b^n > h_c^n$, suy ra

$$\frac{c^n}{b^n} = \frac{h_b^n}{h_c^n} = \frac{c^n - h_b^n}{b^n - h_c^n}.$$

Vì $c < b$ nên $\dfrac{c^n}{b^n} < 1$, kéo theo $\dfrac{c^n - h_b^n}{b^n - h_c^n} < 1 \implies c^n - h_b^n < b^n - h_c^n \implies c^n + h_c^n < b^n + h_b^n$.
- **Trường hợp $\widehat{BAC} = 90^\circ$:** Khi đó $c = h_b$, $b = h_c$ nên $c^n + h_c^n = b^n + h_b^n$.

Tóm lại, với $AB < AC$ ta có $c^n + h_c^n \le b^n + h_b^n$ với mọi $n \in \mathbb{N}^*$; dấu bằng xảy ra khi và chỉ khi $\widehat{BAC} = 90^\circ$ (đề bài cần bổ sung điều kiện $\widehat{BAC} \ne 90^\circ$). *(Nguyễn Xuân Bình — tuyên dương các học sinh Quảng Ngãi giải tốt.)*

### Bài T3/427

*Tìm các số nguyên dương $n$ sao cho $A = \left[\dfrac{n^2 + n - 5}{2}\right]$ là số nguyên tố.*

**Lời giải.** Gọi $\mathcal{P}$ là tập hợp các số nguyên tố.
- **Trường hợp 1:** $n = 2k$ ($k \in \mathbb{N}^*$). Khi đó

$$A = \left[\frac{4k^2 + 2k - 5}{2}\right] = [2k^2 + k - 2{,}5] = 2k^2 + k - 3 = (k - 1)(2k + 3).$$

Vì $2k + 3 > 1$, để $A \in \mathcal{P}$ ta phải có $k - 1 = 1$ và $2k + 3 \in \mathcal{P}$, suy ra $k = 2$, $A = 7 \in \mathcal{P}$ (thỏa mãn), tức $n = 4$.
- **Trường hợp 2:** $n = 2k + 1$ ($k \in \mathbb{N}$). Khi đó

$$A = \left[\frac{(2k+1)^2 + 2k + 1 - 5}{2}\right] = [2k^2 + 3k - 1{,}5] = 2k^2 + 3k - 2 = (2k - 1)(k + 2).$$

Vì $k + 2 > 1$, để $A \in \mathcal{P}$ phải có $2k - 1 = 1$ và $k + 2 \in \mathcal{P}$, suy ra $k = 1$, $A = 3 \in \mathcal{P}$ (thỏa mãn), tức $n = 3$.

Vậy $n = 3$ hoặc $n = 4$. $\blacksquare$ *(Trần Hữu Nam — tuyên dương nhiều học sinh Vĩnh Phúc, Phú Thọ, Hà Nam, Nghệ An, Thanh Hóa, Bình Định, TP. HCM.)*

### Bài T4/427

*Tìm nghiệm nguyên dương của phương trình $\sqrt{x + y} - \sqrt{x} - \sqrt{y} + 2 = 0$ $\qquad (1)$.*

**Lời giải.** Ta biến đổi

$$(1) \iff \sqrt{x+y} + 2 = \sqrt{x} + \sqrt{y} \iff 2\sqrt{x+y} + 2 = \sqrt{xy} \tag{2}$$

$$\implies 4(x + y) + 8\sqrt{x+y} + 4 = xy. \tag{3}$$

Do $x, y \in \mathbb{N}^*$, từ $(3)$ suy ra $\sqrt{x+y} \in \mathbb{N}^*$, kết hợp $(2)$ suy ra $\sqrt{xy} \in \mathbb{N}^*$ và $\sqrt{xy} \vdots 2$. Đặt $\sqrt{xy} = 2a$ ($a \in \mathbb{N}^*$) thì $\sqrt{x+y} = a - 1$, nên

$$\begin{cases} xy = 4a^2, \\ x + y = (a - 1)^2. \end{cases}$$

Theo định lí Viète đảo, $x, y$ là nghiệm của $X^2 - (a-1)^2 X + 4a^2 = 0$ $\qquad (4)$, với $\Delta = (a-1)^4 - 16a^2 = (a+1)^2(a^2 - 6a + 1)$. Để $(4)$ có hai nghiệm nguyên dương thì $a \ge 2$ và $a^2 - 6a + 1 = b^2$ ($b \in \mathbb{N}$), tức $(a - 3)^2 - b^2 = 8 \iff (a + b - 3)(a - b - 3) = 8$.

Vì $a + b - 3 \ge a - b - 3$, cùng tính chẵn lẻ và $a + b - 3 \ge -1$, ta chỉ có $a + b - 3 = 4$ và $a - b - 3 = 2$, giải ra $a = 6, b = 1$. Khi đó $(4)$ có nghiệm $9$ và $16$. Vậy nghiệm nguyên dương $(x; y)$ là $(9; 16)$ và $(16; 9)$. $\blacksquare$

*Nhận xét:* Có thể phân tích thành $(\sqrt{x} - 2)(\sqrt{y} - 2) = 2$, nhưng cần chứng minh chặt chẽ $\sqrt{x}, \sqrt{y} \in \mathbb{N}^*$ từ $\sqrt{xy}, \sqrt{x} + \sqrt{y} \in \mathbb{N}^*$ (đặt $\sqrt{x} + \sqrt{y} = m \implies \sqrt{xy} + x = m\sqrt{x} \implies \sqrt{x} \in \mathbb{N}^*$). *(Phạm Thị Bạch Ngọc — tuyên dương các học sinh Phú Thọ, Hà Nam, Vĩnh Phúc, Nghệ An, TP. HCM, Phú Yên.)*

### Bài T5/427

*Cho tam giác $ABC$ vuông ở $A$. Hai đường phân giác $BD$ và $CE$ cắt nhau ở $O$. Biết diện tích tam giác $BOC$ bằng $a$. Tính tích $BD \cdot CE$ theo $a$.*

**Lời giải.** *(Xem hình)* Đặt $BC = x, CA = y, AB = z$. Theo tính chất đường phân giác:

$$\frac{DA}{DC} = \frac{z}{x} \implies DA = \frac{yz}{z + x}; \qquad \frac{OB}{OD} = \frac{AB}{DA} \implies \frac{OB}{BD} = \frac{x + z}{x + y + z}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/431/figures/fig-11-t5-427.svg' | relative_url }}" alt="Hình vẽ Bài T5/427">
  <figcaption>Hình vẽ Bài T5/427</figcaption>
</figure>

Tương tự $\dfrac{OC}{CE} = \dfrac{x + y}{x + y + z}$. Vì $y^2 + z^2 = x^2$ nên

$$\frac{OB \cdot OC}{BD \cdot CE} = \frac{(x+y)(x+z)}{(x+y+z)^2} = \frac{x^2 + xy + xz + yz}{2(x^2 + xy + xz + yz)} = \frac{1}{2} \implies BD \cdot CE = 2\,OB \cdot OC.$$

Kẻ $BH \perp OC$. Do $\widehat{BOC} = 135^\circ$ nên $\triangle BHO$ vuông cân tại $H$, suy ra $S_{BOC} = \dfrac{1}{2}BH \cdot OC = \dfrac{\sqrt{2}}{4}OB \cdot OC = a \implies OB \cdot OC = 2a\sqrt{2}$. Vậy $BD \cdot CE = 4a\sqrt{2}$. $\blacksquare$ *(Hồ Quang Vinh — tuyên dương nhiều học sinh trên cả nước.)*

### Bài T6/427

*Giải hệ phương trình*

$$\begin{cases} 2\sqrt[4]{\dfrac{x^4}{3} + 4} = 1 + \sqrt{\dfrac{3}{2}}\,|y|, \\ 2\sqrt[4]{\dfrac{y^4}{3} + 4} = 1 + \sqrt{\dfrac{3}{2}}\,|x|. \end{cases}$$

**Lời giải.** Nếu $|x| > |y|$ thì vế trái PT1 lớn hơn vế trái PT2, suy ra $|y| > |x|$ (vô lí); tương tự $|x| < |y|$ cũng vô lí. Vậy $|x| = |y|$. Thay vào PT1 rồi bình phương hai vế:

$$4\sqrt{\frac{x^4}{3} + 4} = 1 + \frac{3}{2}x^2 + 2\sqrt{\frac{3}{2}}\,|x|. \tag{2}$$

Theo bất đẳng thức Bunyakovsky:

$$4\sqrt{\frac{x^4}{3} + 4} = \sqrt{\left(\frac{x^4}{3} + 4\right)\left(\frac{6^2}{3} + 4\right)} \ge \frac{6x^2}{3} + 4 = 2x^2 + 4. \tag{3}$$

Từ $(2)$ và $(3)$ suy ra $2x^2 + 4 \le 1 + \dfrac{3}{2}x^2 + 2\sqrt{\dfrac{3}{2}}\,|x| \iff (|x| - \sqrt{6})^2 \le 0 \iff |x| = \sqrt{6}$. Hệ có $4$ nghiệm $(x; y) \in \{(\sqrt{6}; \sqrt{6}), (\sqrt{6}; -\sqrt{6}), (-\sqrt{6}; -\sqrt{6}), (-\sqrt{6}; \sqrt{6})\}$. $\blacksquare$ *(Nguyễn Thị Trang — tuyên dương đông đảo học sinh trên cả nước.)*

### Bài T7/427

*Cho tam giác $ABC$ có $AB = 9$, $BC = \sqrt{39}$, $CA = \sqrt{201}$. Tìm điểm $M$ thuộc đường tròn $(C; \sqrt{3})$ sao cho tổng $MA + MB$ lớn nhất.*

**Lời giải.** Lấy $N$ trên đoạn $AB$ sao cho $BN = 3$. Giả sử tia đối của tia $CN$ cắt $(C; \sqrt{3})$ tại $D$. Dùng định lí côsin trong $\triangle BCN$ và $\triangle ABC$:

$$CN^2 = BC^2 + BN^2 - 2BC \cdot BN \cos B = 75 \implies CN = 5\sqrt{3},$$

và $\cos\widehat{CNB} = \dfrac{CN^2 + NB^2 - BC^2}{2CN \cdot BN} = \dfrac{\sqrt{3}}{2} \implies \widehat{CNB} = 30^\circ$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/431/figures/fig-11-t7-427.svg' | relative_url }}" alt="Hình vẽ Bài T7/427">
  <figcaption>Hình vẽ Bài T7/427</figcaption>
</figure>

Vì $ND = NC + CD = 6\sqrt{3}$, áp dụng định lí côsin cho $\triangle DBN$ và $\triangle DAN$ tính được $DB = 3\sqrt{7}$, $DA = 6\sqrt{7}$. Nhận thấy $\dfrac{DA}{DB} = \dfrac{NA}{NB} = 2$ nên $DN$ là phân giác góc $ADB$.

Xét elip $(E)$ đi qua $D$ có hai tiêu điểm $A, B$; mọi điểm $P \in (E)$ đều thỏa $PA + PB = DA + DB = 9\sqrt{7}$. Đặt $PA = x$, $PB = 9\sqrt{7} - x$. Từ $\cos\widehat{PNA} + \cos\widehat{PNB} = 0$ trong hai tam giác $PAN, PBN$ suy ra

$$PN^2 = \frac{PA^2 + 2PB^2}{3} - 18 = \frac{x^2 + 2(9\sqrt{7} - x)^2}{3} - 18 = \frac{3(x - 6\sqrt{7})^2}{3} + 108 \ge ND^2 \implies PN \ge ND.$$

Vậy đường tròn $(N; ND = 6\sqrt{3})$ tiếp xúc trong với $(E)$ tại $D$ và $D'$, kéo theo $(C; \sqrt{3})$ tiếp xúc trong với $(E)$ tại $D$. Do đó mọi $M \in (C; \sqrt{3})$ đều nằm trong $(E)$, suy ra $MA + MB \le DA + DB = 9\sqrt{7}$, đạt cực đại duy nhất khi $M \equiv D$. $\blacksquare$ *(Nguyễn Thanh Hồng — ghi nhận bạn Đỗ Trọng Đạt, THPT chuyên Thái Bình có kết quả đúng.)*

### Bài T8/427

*Chứng minh rằng với mọi tam giác $ABC$ ta luôn có*

$$\sqrt{\left(\tan\frac{A}{2}+\tan\frac{B}{2}\right)\left(\tan\frac{B}{2}+\tan\frac{C}{2}\right)} + \sqrt{\left(\tan\frac{B}{2}+\tan\frac{C}{2}\right)\left(\tan\frac{C}{2}+\tan\frac{A}{2}\right)} + \sqrt{\left(\tan\frac{C}{2}+\tan\frac{A}{2}\right)\left(\tan\frac{A}{2}+\tan\frac{B}{2}\right)} \le 2(\cot A + \cot B + \cot C).$$

**Lời giải.** Gọi vế trái là $M$. Áp dụng bất đẳng thức Cauchy cho từng số hạng:

$$M \le 2\left(\tan\frac{A}{2} + \tan\frac{B}{2} + \tan\frac{C}{2}\right). \tag{1}$$

Lại có $\sin(A+B) = \sin C > 0$, $\cos(A-B) \le 1$, $\cos(A+B) = -\cos C$, nên

$$\cot A + \cot B = \frac{\sin(A+B)}{\sin A \sin B} = \frac{2\sin C}{\cos(A-B) - \cos(A+B)} \ge \frac{2\sin C}{1 + \cos C} = 2\tan\frac{C}{2}.$$

Cộng ba bất đẳng thức tương tự được $2(\cot A + \cot B + \cot C) \ge 2\!\left(\tan\dfrac{A}{2} + \tan\dfrac{B}{2} + \tan\dfrac{C}{2}\right)$ $\qquad (2)$. Từ $(1)$ và $(2)$ suy ra đpcm; dấu bằng xảy ra khi và chỉ khi $\triangle ABC$ đều. $\blacksquare$ *(Nguyễn Anh Dũng — tuyên dương các học sinh giải tốt.)*

### Bài T9/427

*Cho $N = 1 + 10 + 10^2 + \dots + 10^{4023}$. Tìm chữ số thứ $2013$ sau dấu phẩy của $\sqrt{N}$ trong hệ cơ số $10$.*

**Lời giải** *(theo bạn Phan Đức Nhật Minh, Phú Thọ).* Xét bài toán tổng quát với $N = \underbrace{11\dots 1}_{2n}$, khi đó $9N + 1 = 10^{2n}$. Ta có

$$\bigl(\underbrace{33\dots 3}_{n},\,\underbrace{33\dots 3}_{n}1\bigr)^2 = \left(\frac{30N + 1}{10^{n+1}}\right)^2 = \frac{900N^2 + 60N + 1}{100(9N + 1)} < N, \tag{1}$$

$$\bigl(\underbrace{33\dots 3}_{n},\,\underbrace{33\dots 3}_{n}2\bigr)^2 = \left(\frac{30N + 2}{10^{n+1}}\right)^2 = \frac{900N^2 + 120N + 4}{100(9N + 1)} > N. \tag{2}$$

Suy ra chữ số thứ $n + 1$ sau dấu phẩy của $\sqrt{N}$ luôn là $1$. Với $n = 2012$, chữ số thứ $2013$ sau dấu phẩy của $\sqrt{N}$ là $1$. $\blacksquare$ *(Đặng Hùng Thắng — tuyên dương các học sinh giải tốt.)*

### Bài T10/427

*Tìm giá trị lớn nhất và nhỏ nhất của $P = \dfrac{a-b}{c} + \dfrac{b-c}{a} + \dfrac{c-a}{b}$ với $a, b, c > 0$ thỏa mãn $\min\{a, b, c\} \ge \dfrac{1}{4}\max\{a, b, c\}$.*

**Lời giải.** Biến đổi đồng nhất thức:

$$P = \frac{a-b}{c} + \frac{b-c}{a} + \frac{c-b+b-a}{b} = -\frac{(a-b)(b-c)(c-a)}{abc}.$$

Vì vai trò $a, b, c$ trong $|P|$ đối xứng, giả sử $a \ge b \ge c > 0$, suy ra $c \ge \dfrac{a}{4}$. Khi đó

$$|P| = \frac{(a-b)(b-c)(a-c)}{abc} \le \frac{(a-b)\left(b - \dfrac{a}{4}\right)\left(a - \dfrac{a}{4}\right)}{ab \cdot \dfrac{a}{4}} = \frac{3}{4} \cdot \frac{(a-b)(4b-a)}{ab} = \frac{3}{4} \cdot \frac{ab - (a - 2b)^2}{ab} \le \frac{3}{4}.$$

Đẳng thức $|P| = \dfrac{3}{4}$ xảy ra khi $b = \dfrac{a}{2}, c = \dfrac{a}{4}$ (cho $P = \dfrac{3}{4}$), hoặc $b = \dfrac{a}{4}, c = \dfrac{a}{2}$ (cho $P = -\dfrac{3}{4}$). Vậy $\max P = \dfrac{3}{4}$ và $\min P = -\dfrac{3}{4}$. $\blacksquare$ *(Nguyễn Minh Đức — ghi nhận bạn Vũ Đình Tài, THCS Trần Đăng Ninh, Nam Định.)*

### Bài T11/427

*Cho dãy hàm số $S_n(x) = \cos^3 x - \dfrac{1}{3}\cos^3 3x + \dfrac{1}{3^2}\cos^3 3^2x - \dots + \left(-\dfrac{1}{3}\right)^n \cos^3 3^n x$. Tìm tất cả số thực $x$ sao cho $\lim S_n(x) = \dfrac{3 - 3x}{4}$.*

**Lời giải.** Từ $\cos^3 t = \dfrac{1}{4}(3\cos t + \cos 3t)$, ta viết

$$\left(-\frac{1}{3}\right)^k \cos^3 3^k x = -\frac{3}{4}\left[\left(-\frac{1}{3}\right)^{k+1}\cos 3^{k+1}x - \left(-\frac{1}{3}\right)^k \cos 3^k x\right].$$

Cộng sai phân từ $k = 0$ đến $n$:

$$S_n(x) = -\frac{3}{4}\left[-\cos x + \left(-\frac{1}{3}\right)^{n+1}\cos 3^{n+1}x\right].$$

Cho $n \to \infty$ được $\lim_{n \to \infty} S_n(x) = \dfrac{3}{4}\cos x$. Phương trình trở thành $\dfrac{3}{4}\cos x = \dfrac{3 - 3x}{4} \iff x - 1 + \cos x = 0$.

Xét $f(x) = x - 1 + \cos x$ có $f(0) = 0$. Với $x < 0$ thì $f(x) < 0$; với $x \ge 2$ thì $f(x) > 0$; trên $(0; 2)$ có $f'(x) = 1 - \sin x > 0$ (trừ $x = \frac{\pi}{2}$) nên $f(x)$ đồng biến. Vậy $x = 0$ là nghiệm duy nhất. $\blacksquare$ *(Nguyễn Văn Mậu — tuyên dương các học sinh giải đúng.)*

### Bài T12/427

*Cho tứ giác $ABCD$ không nội tiếp. Gọi $A', B', C', D'$ lần lượt là tâm đường tròn ngoại tiếp các tam giác $BCD, CDA, DAB, ABC$, và $A'', B'', C'', D''$ lần lượt là tâm các đường tròn Euler của các tam giác đó. Chứng minh rằng các tứ giác $A'B'C'D'$ và $A''B''C''D''$ lồi và đồng dạng ngược hướng.*

**Lời giải.** Kí hiệu $\uparrow\uparrow$ (cùng hướng), $\uparrow\downarrow$ (ngược hướng) giữa hai tam giác; $A, B / XY$ (cùng phía bờ $XY$) và $A / XY / B$ (khác phía bờ $XY$).

Ta sử dụng các bổ đề cơ bản về định hướng mặt phẳng:
- **Bổ đề 1:** Nếu $BC \perp B'C'$, $CA \perp C'A'$, $AB \perp A'B'$ thì $\triangle ABC$ và $\triangle A'B'C'$ đồng dạng cùng hướng.
- **Bổ đề 2–4:** Tính phản xạ, truyền của quan hệ định hướng tam giác và tiêu chuẩn cùng phía/khác phía bờ $AB$ qua định hướng $\triangle MAB, \triangle NAB$.
- **Bổ đề 5:** Nếu tứ giác lồi $ABCD$ không nội tiếp và $X, Y, Z, T$ là tâm ngoại tiếp $BCD, CDA, DAB, ABC$ thì $XYZT$ là tứ giác lồi.

*Chứng minh Bổ đề 5:* *(Hình 1)* Gọi $M, N$ là trung điểm $CB, CD$; $P = MN \cap AB$, $Q = MN \cap AD$. Do các đường nối tâm vuông góc với dây cung chung và $QN \parallel PM \parallel BD$, theo Bổ đề 1 ta có $\triangle XYZ \uparrow\uparrow \triangle NDQ$ và $\triangle XTZ \uparrow\uparrow \triangle MBP$. Lần theo chuỗi đổi hướng qua $D/NQ/C$, $Q/CN/M$, $N/CM/P$, $C/MP/B$ ta thu được $\triangle NDQ \uparrow\downarrow \triangle MBP$, suy ra $\triangle XYZ \uparrow\downarrow \triangle XTZ$, nên $Y / XZ / T$. Tương tự $X / YT / Z$, vậy $XYZT$ lồi.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/431/figures/fig-11-t12-h1.svg' | relative_url }}" alt="Hình 1 — Bài T12/427">
  <figcaption>Hình 1 (Bài T12/427)</figcaption>
</figure>

- **Bổ đề 6:** Bốn đường tròn Euler của các tam giác $BCD, CDA, DAB, ABC$ cùng đi qua một điểm $E$ (xem T9/280, TH&amp;TT số 280).
- **Bổ đề 7:** Cho tứ giác lồi $ABCD$ và bốn điểm $X, Y, Z, T$. Nếu $\triangle XYT, \triangle ZYT$ lần lượt đồng dạng cùng hướng (hoặc ngược hướng) với $\triangle ABD, \triangle CBD$ thì $XYZT$ lồi và đồng dạng cùng hướng (hoặc ngược hướng) với $ABCD$.

*Trở lại T12/427:* *(Hình 2)* Gọi $M, N, P, Q, R, S$ là trung điểm $AB, CD, AC, DB, AD, BC$. Bốn đường tròn Euler $(SNQ), (NRP), (RMQ), (MSP)$ cùng đi qua điểm $E$ (Bổ đề 6). Theo Bổ đề 5, tứ giác $A'B'C'D'$ lồi.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/431/figures/fig-11-t12-h2.svg' | relative_url }}" alt="Hình 2 — Bài T12/427">
  <figcaption>Hình 2 (Bài T12/427)</figcaption>
</figure>

Dùng góc định hướng:

$$(B''C'', B''D'') \equiv (ER, EP) \equiv (NR, NP) \equiv (AC, AD) \equiv (B'D', B'C') \equiv -(B'C', B'D') \pmod{\pi}.$$

Tương tự $(C''D'', C''B'') \equiv -(C'B', C'D') \pmod{\pi}$, suy ra $\triangle C''B''D''$ và $\triangle C'B'D'$ đồng dạng ngược hướng; tương tự $\triangle A''B''D''$ và $\triangle A'B'D'$ đồng dạng ngược hướng. Áp dụng Bổ đề 7, hai tứ giác $A'B'C'D'$ và $A''B''C''D''$ lồi và đồng dạng ngược hướng. $\blacksquare$ *(Nguyễn Minh Hà — ghi nhận hai bạn Nguyễn Trung Hiếu, Hưng Yên và Hoàng Đỗ Kiên, Vĩnh Phúc.)*

### Bài L1/427

*Một con lắc lò xo ($k = 50\text{ N/m}$) dao động điều hòa trên trục $Ox$ quanh vị trí cân bằng $O$. Cứ sau $0{,}05\text{ s}$ vật nặng lại cách $O$ một khoảng như cũ. Lấy $\pi^2 = 10$. Xác định khối lượng vật nặng.*

**Lời giải.** Có hai trường hợp:
- Nếu các vị trí đó là hai vị trí biên thì $\dfrac{T}{2} = 0{,}05\text{ s} \implies T = 0{,}1\text{ s}$. Từ $T = 2\pi\sqrt{\dfrac{m}{k}}$ tính được $m = 0{,}0125\text{ kg}$.
- Nếu các vị trí đó không phải vị trí biên thì chúng có tọa độ $x = \pm\dfrac{A}{\sqrt{2}}$, khi đó $\dfrac{T}{4} = 0{,}05\text{ s} \implies T = 0{,}2\text{ s}$, tính được $m = 0{,}05\text{ kg}$. $\blacksquare$ *(Nguyễn Xuân Quang — tuyên dương các học sinh giải tốt.)*

### Bài L2/427

*Cho mạch dao động điện từ lí tưởng gồm cuộn cảm thuần $L$, hai tụ điện $C_1, C_2$ ($C_1 < C_2$) và khóa $K$ mắc song song với $C_2$ (xem hình). Ban đầu khóa $K$ đóng, mạch dao động tự do. Khi điện áp hai bản tụ $C_1$ đạt cực đại $U_0$ thì ngắt khóa $K$.*
a) *Tìm tỉ số cường độ dòng điện cực đại trước và sau khi ngắt $K$.*
b) *Khi cường độ dòng điện sau lúc ngắt $K$ có độ lớn $|i| = \dfrac{U_0}{2}\sqrt{\dfrac{C_1C_2}{L(C_1+C_2)}}$, tìm độ lớn điện tích tụ $C_1$.*
c) *Sau khi ngắt $K$, tìm $|i|$ tại thời điểm điện áp trên tụ $C_1$ bằng $0$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/431/figures/fig-11-l2-427.svg' | relative_url }}" alt="Mạch dao động LC có khóa K — Bài L2/427">
  <figcaption>Sơ đồ mạch điện Bài L2/427</figcaption>
</figure>

**Lời giải.**
a) Trước khi ngắt $K$: $\dfrac{LI_{01}^2}{2} = \dfrac{C_1U_0^2}{2} \implies I_{01} = U_0\sqrt{\dfrac{C_1}{L}}$ $\qquad (1)$.

Ngay khi ngắt $K$ ($t = 0$), dòng điện $i = 0$ nên $i = I_{02}\sin\omega t$ với $\omega = \sqrt{\dfrac{C_1 + C_2}{LC_1C_2}}$. Gọi điện tích hai tụ là $q_1$ và $q_2 = q_0 - q_1$ (với $q_0 = C_1U_0$). Bảo toàn năng lượng:

$$\frac{q_0^2}{2C_1} = \frac{Li^2}{2} + \frac{q_1^2}{2C_1} + \frac{(q_0 - q_1)^2}{2C_2} \implies Li^2 = -q_1^2\left(\frac{1}{C_1} + \frac{1}{C_2}\right) + \frac{2q_0q_1}{C_2} + q_0^2\left(\frac{1}{C_1} - \frac{1}{C_2}\right). \tag{3}$$

Vế phải đạt cực đại khi $q_1 = \dfrac{q_0C_1}{C_1 + C_2}$, suy ra $I_{02} = q_0\sqrt{\dfrac{C_2}{LC_1(C_1 + C_2)}} = U_0\sqrt{\dfrac{C_1C_2}{L(C_1 + C_2)}}$ $\qquad (4)$.

Từ $(1)$ và $(4)$ suy ra $\dfrac{I_{01}}{I_{02}} = \sqrt{\dfrac{C_1 + C_2}{C_2}}$.

b) Thay $Li^2 = \dfrac{q_0^2 C_2}{C_1(C_1 + C_2)}\sin^2\omega t$ vào $(3)$ và giải phương trình bậc hai theo $q_1$ với điều kiện đầu $q_1(0) = q_0$, ta được

$$q_1 = \frac{q_0C_1}{C_1 + C_2} + \frac{q_0C_2\cos\omega t}{C_1 + C_2}. \tag{5}$$

Khi $|i| = \dfrac{1}{2}I_{02}$ thì $|\sin\omega t| = \dfrac{1}{2} \implies \cos\omega t = \pm\dfrac{\sqrt{3}}{2}$. Thay vào $(5)$ được

$$|q_1| = \frac{C_1U_0\left(C_1 + \dfrac{\sqrt{3}}{2}C_2\right)}{C_1 + C_2} \quad \text{hoặc} \quad |q_1| = \left|\frac{C_1U_0\left(C_1 - \dfrac{\sqrt{3}}{2}C_2\right)}{C_1 + C_2}\right|.$$

c) Khi $u_1 = 0 \iff q_1 = 0$, từ $(5)$ có $\cos\omega t = -\dfrac{C_1}{C_2} \implies \sin^2\omega t = 1 - \dfrac{C_1^2}{C_2^2}$, nên $|i| = U_0\sqrt{\dfrac{C_1(C_2 - C_1)}{LC_2}}$. $\blacksquare$ *(Nguyễn Văn Thuận — tuyên dương Đặng Phúc Cường, Nam Định và Nguyễn Nhật Hân, Quảng Ngãi.)*
