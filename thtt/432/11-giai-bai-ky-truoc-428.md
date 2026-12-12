---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 428) & Đọc lại cho đúng"
slug: "11-giai-bai-ky-truoc-428"
section: "Giải bài kì trước"
author: "Ban Biên tập & Cộng tác viên"
issue: 432
month: "06"
year: 2013
magazine_pages: "18–25"
pages: "18–25"
lang: vi
permalink: /thtt/432/11-giai-bai-ky-truoc-428/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/432/photos/header-giai-bai.webp' | relative_url }}" alt="Giải bài kì trước">
</figure>

### Bài T1/428

*Tìm tất cả các bộ ba số nguyên tố $a, b, c$ (có thể bằng nhau) sao cho $abc < ab + bc + ca$.*

**Lời giải.** Giả sử $a \le b \le c$. Khi đó $abc < ab + bc + ca \le 3bc \implies a < 3 \implies a = 2$. Thay $a = 2$ được $bc < 2(b + c)$ $\qquad (2)$. Do $b \le c$ nên $bc < 4c \implies b < 4 \implies b \in \{2, 3\}$.
- Với $b = 2$: $2c < 4 + 2c$, đúng với mọi số nguyên tố $c$.
- Với $b = 3$: $3c < 6 + 2c \implies c < 6 \implies c \in \{3, 5\}$.

Kết luận: $(2; 2; c)$, $(2; 3; 3)$, $(2; 3; 5)$ với $c$ là số nguyên tố tùy ý, cùng các hoán vị. $\blacksquare$ *(Việt Hải — tuyên dương nhiều học sinh Phú Thọ, Vĩnh Phúc, Hà Nội, Nghệ An, Quảng Ngãi.)*

### Bài T2/428

*Cho $\triangle ABC$ vuông tại $A$, đường cao $AH$, $\widehat{ACB} = 30^\circ$. Dựng tam giác đều $ACD$ ($D, B$ khác phía bờ $AC$). Gọi $K$ là hình chiếu của $H$ lên $AC$; đường thẳng qua $H$ song song $AD$ cắt $AB$ kéo dài tại $M$. Chứng minh $D, K, M$ thẳng hàng.*

**Lời giải.** *(Xem hình)* Gọi $F$ là trung điểm $AC$ thì $DF \perp AC$. Vì $\widehat{CAH} = 60^\circ$ và $AH = \dfrac{AC}{2} = AF$ nên $\triangle AHF$ đều, suy ra $\widehat{AFH} = \widehat{CAD} = 60^\circ \implies HF \parallel AD$. Mà $MH \parallel AD$ nên $M, H, F$ thẳng hàng.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/432/figures/fig-11-t2-428.svg' | relative_url }}" alt="Hình vẽ Bài T2/428">
  <figcaption>Hình vẽ Bài T2/428</figcaption>
</figure>

Vì $HK \perp AC$ nên $AK = KF$. Ta có $\triangle AMF = \triangle FDA$ (g.c.g) $\implies AM = DF$, dẫn đến $\triangle AMK = \triangle FDK$ (c.g.c) $\implies \widehat{AKM} = \widehat{DKF}$. Do đó $\widehat{DKM} = \widehat{DKF} + \widehat{FKM} = \widehat{AKM} + \widehat{FKM} = 180^\circ$, tức $D, K, M$ thẳng hàng. $\blacksquare$ *(Nguyễn Xuân Bình — tuyên dương các học sinh giải đúng.)*

### Bài T3/428

*Xét bàn cờ $6 \times 6$ bị khoét $4$ ô ở $4$ góc (xem hình). Tìm số ô nhỏ nhất cần tô đen sao cho mọi hình dấu $+$ gồm $5$ ô đều chứa ít nhất $1$ ô đen.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/432/figures/fig-11-t3-428-de.svg' | relative_url }}" alt="Bàn cờ 6x6 khoét 4 góc — Bài T3/428">
</figure>

**Lời giải.** Ta cắt được $4$ hình dấu $+$ đôi một rời nhau như Hình 1 nên cần ít nhất $4$ ô đen. Ngược lại, tô đen đúng $4$ ô như Hình 2 thì mọi dấu $+$ trên bàn cờ đều phủ ít nhất $1$ ô đen. Vậy đáp số là $4$. $\blacksquare$ *(Trần Hữu Nam — tuyên dương Đỗ Đăng Dương, Hà Nam và Đỗ Nguyễn Vĩnh Huy, TP. HCM.)*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/432/figures/fig-11-t3-428-giai.svg' | relative_url }}" alt="Hình 1 và Hình 2 — Lời giải Bài T3/428">
  <figcaption>Hình 1 (4 hình dấu $+$ rời nhau) và Hình 2 (4 ô tô đen thỏa mãn)</figcaption>
</figure>

### Bài T4/428

*Cho $a, b, c \in [1; 2]$. Chứng minh $a^2 + b^2 + c^2 + 3\sqrt[3]{(abc)^2} \ge 2(ab + bc + ca)$.*

**Lời giải.** Đặt $x = \sqrt[3]{a^2}$, $y = \sqrt[3]{b^2}$, $z = \sqrt[3]{c^2}$ ($\ge 0$). Bất đẳng thức trở thành $x^3 + y^3 + z^3 + 3xyz \ge 2\bigl(\sqrt{x^3y^3} + \sqrt{y^3z^3} + \sqrt{z^3x^3}\bigr)$. Theo bất đẳng thức Schur bậc 3:

$$x^3 + y^3 + z^3 + 3xyz \ge xy(x+y) + yz(y+z) + zx(z+x) \ge 2\bigl(\sqrt{x^3y^3} + \sqrt{y^3z^3} + \sqrt{z^3x^3}\bigr)$$

(dùng Cauchy $xy(x+y) \ge 2\sqrt{x^3y^3}$). Dấu bằng khi $a = b = c$. *(Chỉ cần $a, b, c \ge 0$.)* $\blacksquare$ *(Phạm Thị Bạch Ngọc — tuyên dương các học sinh giải tốt.)*

### Bài T5/428

*Cho $\triangle ABC$ không vuông ($AB < AC$), đường cao $AH$, $E, F$ là hình chiếu của $H$ trên $AB, AC$, $D = EF \cap BC$. Trên nửa mặt phẳng bờ $CD$ chứa $A$, vẽ nửa đường tròn đường kính $CD$; qua $B$ kẻ đường vuông góc $CD$ cắt nửa đường tròn tại $K$. Chứng minh $DK$ là tiếp tuyến của $(KEF)$.*

**Lời giải.** *(Xem hình)* Do $AEHF$ nội tiếp nên $\widehat{AFE} = \widehat{AHF} = \widehat{ACB}$, suy ra $BEFC$ nội tiếp. Khi đó $\triangle DEB \sim \triangle DCF$ (g.g) $\implies DE \cdot DF = DB \cdot DC$. Mặt khác trong nửa đường tròn đường kính $CD$ có $DK^2 = DB \cdot DC$, nên $DK^2 = DE \cdot DF \implies \triangle DEK \sim \triangle DKF \implies \widehat{DKE} = \widehat{DFK}$. Vậy $DK$ tiếp xúc $(KEF)$. $\blacksquare$ *(Hồ Quang Vinh — tuyên dương nhiều học sinh giải tốt.)*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/432/figures/fig-11-t5-428.svg' | relative_url }}" alt="Hình vẽ Bài T5/428">
  <figcaption>Hình vẽ Bài T5/428</figcaption>
</figure>

### Bài T6/428

*Cho $ax^3 - x^2 + ax - b = 0$ ($a \ne 0, a \ne b$) có ba nghiệm thực dương. Tìm giá trị lớn nhất của $P = \dfrac{11a^2 - 3\sqrt{3}ab - \frac{1}{3}}{9b - 10(\sqrt{3}a - 1)}$.*

**Lời giải.** Gọi $p, q, r > 0$ là ba nghiệm; theo Viète: $p + q + r = \dfrac{1}{a}$, $pq + qr + rp = 1$, $pqr = \dfrac{b}{a}$. Đặt $p = \tan\dfrac{A}{2}$, $q = \tan\dfrac{B}{2}$, $r = \tan\dfrac{C}{2}$ với $A, B, C \in (0; \frac{\pi}{2})$, $A + B + C = \pi$.

Ta có $\dfrac{1}{a} = \sum \tan\dfrac{A}{2} \ge \sqrt{3} \implies a \le \dfrac{1}{\sqrt{3}}$. Lại có $\dfrac{1+b}{a} = \sum \tan\dfrac{A}{2} + \prod \tan\dfrac{A}{2} \ge \dfrac{10\sqrt{3}}{9}$ (Bài T8/286, TH&amp;TT số 290), suy ra $b \ge \dfrac{10\sqrt{3}}{9}a - 1$. Từ đó $9b - 10(\sqrt{3}a - 1) > 0$ và

$$P \le \frac{11a^2 - 3\sqrt{3}a\left(\frac{10\sqrt{3}}{9}a - 1\right) - \frac{1}{3}}{9\left(\frac{10\sqrt{3}}{9}a - 1\right) - 10(\sqrt{3}a - 1)} = a^2 + 3\sqrt{3}a - \frac{1}{3} = \left(a^2 - \frac{1}{3}\right) + 3(\sqrt{3}a - 1) + 3 \le 3.$$

Đẳng thức khi $a = \dfrac{1}{\sqrt{3}}$, $b = \dfrac{1}{9}$. Vậy $\max P = 3$. $\blacksquare$ *(Tạ Ngọc Trí — tuyên dương các học sinh giải tốt.)*

### Bài T7/428

*Giải hệ phương trình*

$$\begin{cases} \sqrt{x - \frac{1}{4}} + \sqrt{y - \frac{1}{4}} = \sqrt{3}, \\ \sqrt{y - \frac{1}{16}} + \sqrt{z - \frac{1}{16}} = \sqrt{3}, \\ \sqrt{z - \frac{9}{16}} + \sqrt{x - \frac{9}{16}} = \sqrt{3}. \end{cases}$$

**Lời giải.** Đặt $a = x - \dfrac{19}{12}$, $b = y - \dfrac{7}{12}$, $c = z - \dfrac{13}{12}$. Hệ trở thành

$$\sqrt{a + \frac{4}{3}} + \sqrt{b + \frac{1}{3}} = \sqrt{3}, \qquad \sqrt{b + \frac{25}{48}} + \sqrt{c + \frac{49}{48}} = \sqrt{3}, \qquad \sqrt{c + \frac{25}{48}} + \sqrt{a + \frac{49}{48}} = \sqrt{3}.$$

Vì $\sqrt{\frac{4}{3}} + \sqrt{\frac{1}{3}} = \sqrt{3}$ và $\sqrt{\frac{25}{48}} + \sqrt{\frac{49}{48}} = \sqrt{3}$, từ từng phương trình suy ra $ab \le 0$, $bc \le 0$, $ca \le 0$. Do đó $(abc)^2 \le 0 \implies abc = 0$, kéo theo $a = b = c = 0$. Nghiệm duy nhất: $(x; y; z) = \left(\dfrac{19}{12}; \dfrac{7}{12}; \dfrac{13}{12}\right)$. $\blacksquare$ *(Nguyễn Anh Dũng — tuyên dương các học sinh giải tốt.)*

### Bài T8/428

*Cho $ab > 0$ và dãy $u_1 = a$, $u_{n+1} = u_n + b u_n^2$. Tính $\lim_{n \to +\infty} \left(\dfrac{u_1}{u_2} + \dfrac{u_2}{u_3} + \dots + \dfrac{u_n}{u_{n+1}}\right)$.*

**Lời giải.** Không mất tổng quát giả sử $a > 0, b > 0$ (nếu $a, b < 0$ đổi dấu dãy $u_n$ tổng không đổi). Dãy $(u_n)$ tăng ngặt và $\lim u_n = +\infty$. Ta có

$$\sum_{k=1}^n \frac{u_k}{u_{k+1}} = \sum_{k=1}^n \frac{u_k^2}{u_k u_{k+1}} = \frac{1}{b}\sum_{k=1}^n \frac{u_{k+1} - u_k}{u_k u_{k+1}} = \frac{1}{b}\left(\frac{1}{u_1} - \frac{1}{u_{n+1}}\right) \to \frac{1}{bu_1} = \frac{1}{ab}. \quad \blacksquare$$

*(Nguyễn Minh Đức — hoan nghênh các học sinh lớp 10 giải đúng.)*

### Bài T9/428

*Tìm tất cả số nguyên dương $k$ sao cho tồn tại đa thức $f(x) \in \mathbb{Z}[x]$ bậc $n > 1$ thỏa mãn: với mọi số nguyên tố $p$ và $a, b \in \mathbb{N}$, nếu $p \mid (ab - k)$ thì $p \mid \bigl(f(a)f(b) - k\bigr)$.*

**Lời giải** *(theo Lê Hồng Đức, Nghệ An và Hoàng Đỗ Kiên, Vĩnh Phúc).* Với $k = 1$, chọn $f(x) = x^n$ ($n > 1$) thỏa mãn.

Với $k > 1$, xét $f(x) = \sum_{i=0}^n a_{n-i}x^{n-i}$ và đặt $g(x) = x^n f\!\left(\dfrac{k}{x}\right) = \sum_{i=0}^n a_{n-i}k^{n-i}x^i$. Với mọi số nguyên tố $p$ mà $(a, p) = 1$, tồn tại $b \in \mathbb{N}$ sao cho $ab \equiv k \pmod{p}$, khi đó $g(a) \equiv a^n f(b) \pmod{p}$, suy ra $p \mid \bigl(g(a)f(a) - ka^n\bigr)$. Chọn $p > \max_{1 \le a \le 3n} |g(a)f(a) - ka^n|$ và $p > 3n$, suy ra $g(a)f(a) - ka^n = 0$ với mọi $1 \le a \le 3n$. Vì $\deg\bigl(g(x)f(x) - kx^n\bigr) \le 2n$ nên $g(x)f(x) \equiv kx^n$.

Do $\deg f = n$ nên $g(x)$ là hằng số $a_n k^n$. Thay $x = 1$ được $g(1)f(1) = k \implies a_n k^n \mid k$, vô lí vì $k > 1, n > 1$. Vậy $k = 1$ là giá trị duy nhất. $\blacksquare$ *(Đặng Hùng Thắng.)*

### Bài T10/428

*Cho $a_i \in [0; \alpha]$ ($i = 1, \dots, n$, $\alpha > 0$) và $S_i = \sum_{k=1}^n a_k - a_i$. Chứng minh $\prod_{i=1}^n (\alpha - a_i) \le \alpha^n \left(1 - \sum_{i=1}^n \dfrac{a_i}{S_i + \alpha}\right)$.*

**Lời giải.** Giả sử $a_1 = \max\{a_1, \dots, a_n\}$, thì $S_i \ge S_1$ nên $\dfrac{a_i}{S_i + \alpha} \le \dfrac{a_i}{S_1 + \alpha}$ *(lưu ý chiều đúng: $S_1 \le S_i \implies \frac{a_i}{S_i+\alpha} \le \frac{a_i}{S_1+\alpha}$? Không: muốn chặn trên $1 - \sum \frac{a_i}{S_i+\alpha}$ từ dưới, cần $S_1 = \max S_i$ tức $a_1 = \min a_i$, hoặc theo cách viết gốc đặt $a_1 = \max a_i$ thì $S_1 = \min S_i$ và $S_i \ge S_1$, nên $\frac{a_i}{S_1+\alpha} \ge \frac{a_i}{S_i+\alpha}$ — do đó $1 - \sum \frac{a_i}{S_1+\alpha} \le 1 - \sum \frac{a_i}{S_i+\alpha}$ — hoàn toàn chặt chẽ!)*.

Ta chỉ cần chứng minh $\prod_{i=1}^n (\alpha - a_i) \le \alpha^n \left(1 - \sum_{i=1}^n \dfrac{a_i}{S_1 + \alpha}\right) = \alpha^n \dfrac{\alpha - a_1}{S_1 + \alpha}$. Nếu $a_1 = \alpha$ thì hiển nhiên. Nếu $a_1 < \alpha$, rút gọn $\alpha - a_1 > 0$ còn $\bigl[\prod_{i=2}^n (\alpha - a_i)\bigr](S_1 + \alpha) \le \alpha^n$, đúng trực tiếp theo AM–GM cho $n$ số không âm vì tổng của chúng là $n\alpha + S_1 - \sum_{i=2}^n a_i = n\alpha$. Đẳng thức khi $a_1 = \dots = a_n = \alpha$ (hoặc tất cả bằng $0$). $\blacksquare$ *(Nguyễn Văn Mậu — tuyên dương nhiều học sinh giải đúng.)*

### Bài T11/428

*Cho $\triangle ABC$ và điểm $O$ bên trong. Các tia $Ox \parallel AB$, $Oy \parallel BC$, $Oz \parallel CA$ cắt $BC, CA, AB$ tại $D, E, F$. Chứng minh:* a) $S_{DEF} \le \dfrac{1}{3}S_{ABC}$; $\quad$ b) $OD \cdot OE \cdot OF \le \dfrac{1}{27}AB \cdot BC \cdot CA$.

**Lời giải.** *(Xem hình)* Qua $D, E, F$ kẻ các đường song song $CA, AB, BC$ cắt $AB, BC, CA$ tại $M, N, P$. Đặt $S_{ABC} = S$, $S_{AFP} = S_1$, $S_{BMD} = S_2$, $S_{CNE} = S_3$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/432/figures/fig-11-t11-428.svg' | relative_url }}" alt="Hình vẽ Bài T11/428">
  <figcaption>Hình vẽ Bài T11/428</figcaption>
</figure>

a) Vì $ODNE, OEPF, OFMD$ là hình bình hành nên $S_{DEF} = \dfrac{1}{2}S_{DNEPFM}$, do đó $S_{DEF} \le \dfrac{1}{3}S \iff S_1 + S_2 + S_3 \ge \dfrac{1}{3}S$. Ta có $\dfrac{S_1}{S} = \left(\dfrac{DN}{BC}\right)^2$, $\dfrac{S_2}{S} = \left(\dfrac{BD}{BC}\right)^2$, $\dfrac{S_3}{S} = \left(\dfrac{NC}{BC}\right)^2$, suy ra

$$\frac{S_1 + S_2 + S_3}{S} = \left(\frac{BD}{BC}\right)^2 + \left(\frac{DN}{BC}\right)^2 + \left(\frac{NC}{BC}\right)^2 \ge \frac{1}{3}\left(\frac{BD + DN + NC}{BC}\right)^2 = \frac{1}{3}.$$

b) Theo AM–GM:

$$\frac{OD \cdot OE \cdot OF}{AB \cdot BC \cdot CA} = \sqrt{\frac{S_1}{S}\frac{S_2}{S}\frac{S_3}{S}} \le \frac{1}{27}\left(\sqrt{\frac{S_1}{S}} + \sqrt{\frac{S_2}{S}} + \sqrt{\frac{S_3}{S}}\right)^3 = \frac{1}{27}.$$

Đẳng thức ở cả hai câu khi và chỉ khi $O$ là trọng tâm $\triangle ABC$. $\blacksquare$ *(Nguyễn Thanh Hồng — tuyên dương các học sinh giải tốt.)*

### Bài T12/428

*Hai đường tròn $(O)$ và $(O')$ cắt nhau tại $A, B$. Điểm $C \in (O)$, $D \in (O')$ cố định. $P$ di chuyển trên tia đối tia $BA$. Đường tròn $(PBC), (PBD)$ cắt $BD, BC$ tại $E, F$. Chứng minh trung điểm $M$ của $EF$ luôn thuộc một đường thẳng cố định.*

**Lời giải.** *(Xem hình)* Gọi $H, K$ là giao điểm thứ hai cố định của $BD, BC$ với $(O), (O')$. Lấy điểm cố định $P_0 \in AB$, dựng tương ứng $E_0, F_0$, và gọi $N, M_0, M$ lần lượt là trung điểm của $HK, E_0F_0, EF$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/432/figures/fig-11-t12-428.svg' | relative_url }}" alt="Hình vẽ Bài T12/428">
  <figcaption>Hình vẽ Bài T12/428</figcaption>
</figure>

Sử dụng phép đồng dạng xoắn quanh $C$ và $D$ (ba bổ đề về hai tam giác đồng dạng cùng hướng và quỹ tích trung điểm), ta có $\triangle CHE_0, \triangle CHE$ lần lượt đồng dạng cùng hướng với $\triangle CAP_0, \triangle CAP$, suy ra $\dfrac{\overline{HE_0}}{\overline{HE}} = \dfrac{\overline{AP_0}}{\overline{AP}} = \dfrac{\overline{KF_0}}{\overline{KF}}$. Do đó $N, M_0, M$ thẳng hàng, tức $M$ luôn thuộc đường thẳng cố định $NM_0$. $\blacksquare$ *(Nguyễn Minh Hà — tuyên dương các học sinh giải tốt.)*

### Bài L1/428

*Đặt $u = 400\cos 100\pi t$ (V) vào hai đầu mạch $AB$ gồm $R = 50\,\Omega$ nối tiếp đoạn mạch $X$, cường độ hiệu dụng $I = 2\text{ A}$. Tại thời điểm $t$, $u = 400\text{ V}$; tại $t + \dfrac{1}{400}\text{ s}$, $i = 0$ và đang giảm. Tính công suất tiêu thụ của $X$.*

**Lời giải.** Viết $i = 2\sqrt{2}\cos(100\pi t - \varphi)$. Tại $t$: $\cos 100\pi t = 1 \implies \sin 100\pi t = 0$. Tại $t + \dfrac{1}{400}\text{ s}$: $\cos\!\left(100\pi t + \dfrac{\pi}{4} - \varphi\right) = 0 \implies \cos\!\left(\dfrac{\pi}{4} - \varphi\right) = 0$. Vì $i$ đang giảm nên $\varphi = -\dfrac{\pi}{4}$ ($u$ chậm pha hơn $i$ góc $\frac{\pi}{4}$). Công suất trên $X$ là $P_X = UI\cos\varphi - I^2R = 200\text{ W}$. $\blacksquare$ *(Nguyễn Xuân Quang.)*

### Bài L2/428

*Điểm sáng $S$ nằm trên trục chính thấu kính, cách quang tâm $30\text{ cm}$. Di chuyển thấu kính ra xa vật với vận tốc $v = 5\text{ cm/s}$. a) Tính tiêu cự $f$ biết sau $2\text{ s}$ vận tốc ảnh đổi chiều. b) Chứng minh lúc đó khoảng cách vật–ảnh ngắn nhất.*

**Lời giải.** a) Sau $t$ giây: $d_t = 30 + 5t$, $d_t' = \dfrac{d_t f}{d_t - f}$. Quãng đường dịch chuyển ảnh $S = (d_0 + d_0') - (d_t + d_t')$. Đạo hàm $S'(t) = 0$ tại $t = 2\text{ s}$ (khi $d_t = 40\text{ cm}$) cho $d_t = 2f \implies f = 20\text{ cm}$.
b) $L = d_t + d_t' = \dfrac{d_t^2}{d_t - f}$ đạt cực tiểu khi $L' = 0 \iff d_t = 2f = 40\text{ cm}$ (tại $t = 2\text{ s}$), với $L_{\min} = 4f = 80\text{ cm}$. $\blacksquare$ *(Đặng Thanh Hải.)*

### Đọc lại cho đúng

Trên TH&amp;TT số 431 (tháng 5/2013), dòng 8 từ dưới lên, cột trái (trang 1, Thí dụ 1), xin đọc lại là: *"Cho 100 số nguyên dương đầu tiên..."*. Thành thật xin lỗi bạn đọc. *(TH&amp;TT)*
