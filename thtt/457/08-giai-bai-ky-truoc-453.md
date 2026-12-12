---
layout: thtt_article
title: "Giải bài kì trước (Các bài của Số 453)"
slug: "08-giai-bai-ky-truoc-453"
section: "Giải bài kì trước"
author: "THTT"
issue: 457
month: "07"
year: 2015
magazine_pages: "18–25"
pages: "18–25"
lang: vi
permalink: /thtt/457/08-giai-bai-ky-truoc-453/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/457/photos/banner-gbkt.webp' | relative_url }}" alt="Giải bài kỳ trước — THTT Số 457">
  <figcaption>Giải bài kỳ trước — Các bài của Số 453</figcaption>
</figure>

### Bài T1/453

*Tìm các số tự nhiên $x, y, z$ thỏa mãn $x! + y! + z! = \overline{xyz}$, với $\overline{xyz}$ là số tự nhiên có ba chữ số, $n! = 1 \cdot 2 \cdot 3 \dots n$ và $0! = 1$.*

**Lời giải.** Ta có $4! = 24$; $5! = 120$; $6! = 720$. Nếu một trong các số $x, y, z$ bằng $6$ hoặc lớn hơn $6$ thì $\overline{xyz} = x! + y! + z! \ge 720$, suy ra $x \ge 7$, mà $7! > 1000$, suy ra mỗi số $x, y, z$ đều phải nhỏ hơn $6$. Lúc đó $\overline{xyz} = x! + y! + z! \le 5! + 5! + 5! = 360$ nên $x \le 3$. Do $\overline{xyz} \le 3! + y! + z! \le 6 + 5! + 5! = 246$ nên $x \le 2$.

- Xét $x = 2$. Từ $2! + y! + z! = \overline{2yz}$ suy ra $y! + z! > 197 > 4! + 5!$ nên $y = z = 5$. Thử lại ta thấy không thỏa mãn.
- Xét $x = 1$. Từ $1! + y! + z! = \overline{1yz}$ suy ra $4! + 4! < 98 < y! + z! < 200 < 5! + 5!$ nên trong hai số $y, z$ phải có một số bằng $5$ và một số bằng $4$. Thử với $y = 5, z = 4$ ta thấy không thỏa mãn; với $y = 4, z = 5$ thỏa mãn ($1! + 4! + 5! = 145$).

Vậy bài toán có nghiệm duy nhất là: $x = 1, y = 4, z = 5$. $\square$

*Nhận xét.* Nhiều bạn lập luận không đầy đủ hoặc dài dòng. Các bạn có lời giải tốt gồm học sinh đến từ Phú Thọ, Vĩnh Phúc, Hải Phòng. — *VIỆT HẢI*

---

### Bài T2/453

*Cho tam giác $ABC$ có $\widehat{BAC} = 50^\circ$, $\widehat{ABC} = 60^\circ$. Trên cạnh $AB$ và $BC$ lần lượt lấy các điểm $D$ và $E$ sao cho $\widehat{ACD} = \widehat{CAE} = 30^\circ$. Tính số đo góc $\widehat{CDE}$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/457/figures/fig-08-t2.svg' | relative_url }}" alt="Hình vẽ Bài T2/453">
  <figcaption>Hình vẽ Bài T2/453</figcaption>
</figure>

Từ giả thiết ta tính được $\widehat{BAE} = 20^\circ$, $\widehat{BCD} = 40^\circ$. Gọi $K$ là giao điểm của $AE$ và $CD$. Nối $K$ với $B$. Theo giả thiết ta có $KA = KC$. Ta sẽ chứng minh: $KA = KB = KC$. Thật vậy, giả sử $KB < KA$. Khi đó $\widehat{KBA} > \widehat{KAB} = 20^\circ$; $KB < KC \Rightarrow \widehat{KBC} > \widehat{KCB} = 40^\circ$, suy ra $\widehat{ABC} = \widehat{KBA} + \widehat{KBC} > 60^\circ$, trái giả thiết. Tương tự, không xảy ra $KB > KA$, do vậy ta có $KA = KB = KC$ (1).

Ta có $\triangle KAB$ cân tại $K$ nên $\widehat{BKE} = 2\widehat{BAK} = 40^\circ$; $\triangle KBC$ cân tại $K$ nên $\widehat{KBE} = \widehat{KCB} = 40^\circ \Rightarrow \triangle BEK$ cân tại $E$ và $EB = EK$ (2). Ta lại có $\widehat{DKB} = 2\widehat{DCB} = 80^\circ$; $\widehat{KDB} = \widehat{DAC} + \widehat{DCA} = 80^\circ \Rightarrow \triangle BDK$ cân tại $B$ và $BD = BK$ (3). Xét hai tam giác $EBD$ và $EKC$, có $EB = EK$ (theo (2)), $\widehat{EBD} = \widehat{EKC} = 60^\circ$, $BD = KC$ (theo (1) và (3)), do đó $\triangle EBD = \triangle EKC \Rightarrow ED = EC \Rightarrow \triangle EDC$ cân tại $E$. Vậy $\widehat{CDE} = \widehat{DCE} = 40^\circ$. $\square$

*Nhận xét.* 1) Bài toán này có dạng quen thuộc. Ngoài cách giải trên đây, một số bạn còn dùng phương pháp vẽ thêm tam giác đều. 2) Tất cả các bạn tham gia gửi bài đều cho kết quả đúng (gồm nhiều học sinh từ Phú Thọ, Vĩnh Phúc, Hà Nội, Nghệ An, Quảng Ngãi). — *NGUYỄN XUÂN BÌNH*

---

### Bài T3/453

*Cho ba số thực dương $a, b, c$. Tìm giá trị lớn nhất của biểu thức:*

$$T = \frac{a + b + c}{(4a^2 + 2b^2 + 1)(4c^2 + 3)}.$$

**Lời giải.** Đa số các bạn đều sử dụng BĐT Cauchy và BĐT Bunyakovsky để giải bài toán này:

$$\begin{aligned}
(4a^2 + 2b^2 + 1)(4c^2 + 3) &= \left(4a^2 + 2b^2 + \frac{1}{3} + \frac{2}{3}\right)\left(\frac{1}{3} + \frac{2}{3} + 4c^2 + 2\right) \\
&\ge \left(2a \cdot \frac{1}{\sqrt{3}} + \sqrt{2}\,b \cdot \frac{\sqrt{2}}{\sqrt{3}} + \frac{1}{\sqrt{3}} \cdot 2c + \frac{\sqrt{2}}{\sqrt{3}} \cdot \sqrt{2}\right)^2 \\
&= \frac{4}{3}(a + b + c + 1)^2 \\
&\ge \frac{4}{3} \cdot 4 \cdot (a + b + c) \cdot 1 = \frac{16}{3}(a + b + c).
\end{aligned}$$

Suy ra $T = \dfrac{a + b + c}{(4a^2 + 2b^2 + 1)(4c^2 + 3)} \le \dfrac{3}{16}$.

Đẳng thức xảy ra khi và chỉ khi

$$\begin{cases} 2a\sqrt{3} = b\sqrt{3} = \dfrac{1}{\sqrt{3} \cdot 2c} = \dfrac{1}{\sqrt{3}} \\ a + b + c = 1 \end{cases} \Leftrightarrow \begin{cases} a = \dfrac{1}{6} \\ b = \dfrac{1}{3} \\ c = \dfrac{1}{2}. \end{cases}$$

Vậy $T$ đạt giá trị lớn nhất là $\dfrac{3}{16}$. $\square$

*Nhận xét.* Nhiều bạn đến từ Phú Thọ, Hà Nội, Thanh Hóa, Vĩnh Phúc có lời giải tốt nhất. — *NGUYỄN ANH QUÂN*

---

### Bài T4/453

*Cho tam giác $ABC$ nhọn có ba đường cao $AD, BF, CE$ cắt nhau tại $H$. Lấy $K$ trên đoạn $DC$. Vẽ $AS \perp HK$ tại $S$, $EF$ cắt $AH$ tại $I$. Chứng minh rằng $SH$ là phân giác của $\widehat{DSI}$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/457/figures/fig-08-t4.svg' | relative_url }}" alt="Hình vẽ Bài T4/453">
  <figcaption>Hình vẽ Bài T4/453</figcaption>
</figure>

Ta chứng minh được $FH$ là phân giác trong của góc $EFD$. Vì $FA \perp FH$ nên $FA$ là phân giác ngoài của góc $EFD$, ta có

$$\frac{AI}{AD} = \frac{HI}{HD} \Rightarrow \frac{HI}{AI} = \frac{HD}{AD} \tag{1}$$

Qua $H$ kẻ đường thẳng song song với $AS$, cắt $SD$ và $SI$ tại $M, N$ tương ứng. Áp dụng định lí Thalès ta có

$$\frac{HN}{AS} = \frac{HI}{AI} \quad (\text{do } HN \parallel AS) \tag{2}$$

$$\frac{HM}{AS} = \frac{HD}{AD} \quad (\text{do } HM \parallel AS) \tag{3}$$

Từ (1), (2), (3) suy ra $\dfrac{HN}{AS} = \dfrac{HM}{AS}$, suy ra $HN = HM$.

Vậy $\triangle SMN$ là tam giác cân tại $S$, do đó $SK$ là phân giác của góc $DSI$. $\square$

*Nhận xét.* Chỉ có sáu bạn tham gia giải bài toán này và tất cả đều cho lời giải đúng (đến từ Hà Nội, Nghệ An, Thanh Hóa, Vĩnh Phúc). — *NGUYỄN THANH HỒNG*

---

### Bài T5/453

*Cho các số $a, b, c$ dương thỏa mãn $a^4 + b^4 + c^4 \le 2(a^2b^2 + b^2c^2 + c^2a^2)$. Chứng minh ít nhất một trong các phương trình sau vô nghiệm: $ax^2 + 2bx + 2c = 0$, $bx^2 + 2cx + 2a = 0$, $cx^2 + 2ax + 2b = 0$.*

**Lời giải.** *Cách 1.* Giả sử cả ba phương trình $ax^2 + 2bx + 2c = 0$ (1), $bx^2 + 2cx + 2a = 0$ (2), $cx^2 + 2ax + 2b = 0$ (3) đều có nghiệm. Khi đó $\Delta'_1 = b^2 - 2ac \ge 0$; $\Delta'_2 = c^2 - 2ab \ge 0$; $\Delta'_3 = a^2 - 2bc \ge 0$. Suy ra

$$\begin{cases} b^2 \ge 2ac > 0 \\ c^2 \ge 2ab > 0 \\ a^2 \ge 2bc > 0 \end{cases} \Rightarrow \begin{cases} b^4 \ge 4a^2c^2 \\ c^4 \ge 4a^2b^2 \\ a^4 \ge 4b^2c^2 \end{cases} \Rightarrow a^4 + b^4 + c^4 \ge 4a^2b^2 + 4b^2c^2 + 4c^2a^2.$$

Theo giả thiết $a^4 + b^4 + c^4 \le 2(a^2b^2 + b^2c^2 + c^2a^2)$. Suy ra $a^2b^2 + b^2c^2 + c^2a^2 \le 0$. Điều này vô lí vì $a, b, c$ là các số dương. Vậy có ít nhất một trong ba phương trình đã cho vô nghiệm.

*Cách 2.* Theo giả thiết

$$a^4 + b^4 + c^4 \le 2(a^2b^2 + b^2c^2 + c^2a^2) \Rightarrow (a^2 + b^2 + c^2)^2 \le 4(a^2b^2 + b^2c^2 + c^2a^2) \tag{*}$$

Do $a, b, c$ là các số dương nên $2abc(a + b + c) > 0$

$$\Leftrightarrow a^2b^2 + b^2c^2 + c^2a^2 + 2abc(a + b + c) > a^2b^2 + b^2c^2 + c^2a^2 \Leftrightarrow (ab + bc + ca)^2 > a^2b^2 + b^2c^2 + c^2a^2 \tag{**}$$

Từ (\*) và (\*\*) suy ra

$$(a^2 + b^2 + c^2)^2 < 4(ab + bc + ca)^2 \Rightarrow a^2 + b^2 + c^2 < 2ab + 2bc + 2ca$$

$$\Rightarrow \Delta'_1 + \Delta'_2 + \Delta'_3 = a^2 + b^2 + c^2 - 2ab - 2bc - 2ca < 0 \Rightarrow \text{ít nhất một trong các số } \Delta'_1, \Delta'_2, \Delta'_3 \text{ phải là số âm.}$$

Do đó ít nhất một trong ba phương trình đã cho vô nghiệm. $\square$

*Nhận xét.* Đa số các bạn đều giải theo một trong hai cách trên. Tuyên dương các bạn có lời giải tốt từ Hà Nội, Phú Thọ, Bắc Ninh, Vĩnh Phúc, Thanh Hóa, Nghệ An, Hà Tĩnh, Vĩnh Long. — *PHẠM THỊ BẠCH NGỌC*

---

### Bài T6/453

*Giải hệ phương trình:*

$$\begin{cases} x^3 + y^3 = 1 & (1) \\ x^5 + y^5 = 1 & (2) \end{cases} \qquad \text{(I)}.$$

**Lời giải.** *Cách 1* (của bạn Đỗ Hoài Phương, 9C, THCS Tuyết Nghĩa, Quốc Oai, Hà Nội). Vì hệ (I) đối xứng đối với $x$ và $y$ nên ta có thể giả thiết $x \ge y$. Do (1) nên $x > 0$.

- TH1: $y = 0 \Rightarrow x = 1 \Rightarrow (x; y) = (1; 0)$.
- TH2: $y > 0$. Do (1) nên $x, y \in (0; 1)$. Suy ra $1 = x^3 + y^3 > x^5 + y^5 = 1$, mâu thuẫn.
- TH3: $y < 0$. Ta có: (I) $\Leftrightarrow \begin{cases} \dfrac{1}{x^3} - \dfrac{y^3}{x^3} = 1 \\[6pt] \dfrac{1}{x^5} - \dfrac{y^5}{x^5} = 1. \end{cases}$

Do đó, nếu hệ (I) có nghiệm $(x_0; y_0)$ thì hệ (I) cũng có nghiệm $\left(\dfrac{1}{x_0}; \dfrac{-y_0}{x_0}\right)$. Tuy nhiên với $y < 0$ thì theo TH2, $\left(\dfrac{1}{x_0}; \dfrac{-y_0}{x_0}\right)$ không là nghiệm của (I).

Kết luận: hệ (I) có hai nghiệm là $(1; 0)$ và $(0; 1)$.

*Cách 2* (của bạn Vũ Minh Thành, 11 Toán 1, THPT chuyên Hưng Yên, Hưng Yên). Từ hệ (I) suy ra $(1 - y^3)^5 = (1 - y^5)^3$ (3). Khai triển và biến đổi (3) ta được:

$$y^3(y - 1)^3\underbrace{(5y^6 + 15y^5 + 27y^4 + 31y^3 + 27y^2 + 15y + 5)}_{B} = 0 \Leftrightarrow y = 0 \text{ hoặc } y = 1.$$

Từ đây ta tìm được nghiệm của hệ (I). (Chú ý rằng biểu thức

$$B = 5y^4\left(y + \frac{3}{2}\right)^2 + \frac{63}{4}y^2\left(y + \frac{62}{63}\right)^2 + \frac{740}{63}\left(y + \frac{189}{296}\right)^2 + \frac{125}{592} > 0, \quad \forall y \in \mathbb{R}\text{).}$$

*Cách 3* (của nhiều bạn). Ta có:

$$\text{(I)} \Leftrightarrow \begin{cases} (x + y)^3 - 3xy(x + y) = 1 \\ (x^2 + y^2)(x^3 + y^3) - x^2y^2(x + y) = 1. \end{cases}$$

Đặt: $x + y = a$, $xy = b$. Do (1) nên $a > 0$, khi đó hệ (I) trở thành: $\begin{cases} a^3 - 3ab = 1 & (4) \\ a^2 - 2b - ab^2 = 1 & (5). \end{cases}$

Từ (4) suy ra: $b = \dfrac{a^3 - 1}{3a}$, thay vào (5) và biến đổi, ta được:

$$a^6 - 5a^3 + 9a - 5 = 0 \Leftrightarrow (a - 1)^3(a^3 + 3a^2 + 6a + 5) = 0 \Leftrightarrow a - 1 = 0 \;\; (\text{do } a > 0) \Leftrightarrow a = 1 \Rightarrow b = 0.$$

Đến đây ta cũng tìm được nghiệm của (I). $\square$

*Nhận xét.* Tất cả các bạn tham gia đều giải đúng bài này. Nhiều học sinh từ Hà Nội, Vĩnh Phúc, Thái Nguyên, Phú Thọ, Hưng Yên, Nam Định, Thanh Hóa, Nghệ An, Hà Tĩnh, Bình Định, Ninh Thuận, Phú Yên, Long An, Sóc Trăng có lời giải ngắn gọn. — *TRẦN HỮU NAM*

---

### Bài T7/453

*Cho hình chóp tứ giác $S.ABCD$ có đáy $ABCD$ là hình bình hành. Một điểm $M$ di động trên cạnh đáy $AB$ ($M$ khác $A, B$). Mặt phẳng $(\alpha)$ đi qua $M$ đồng thời song song với $SA, BD$. Xác định thiết diện của hình chóp $S.ABCD$ cắt bởi $(\alpha)$ và tìm vị trí điểm $M$ để thiết diện đó có diện tích lớn nhất.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/457/figures/fig-08-t7.svg' | relative_url }}" alt="Hình vẽ Bài T7/453">
  <figcaption>Hình vẽ Bài T7/453</figcaption>
</figure>

Kẻ $MN \parallel BD$ ($N \in AD$); $NP \parallel SA$ ($P \in SD$); $MQ \parallel SA$ ($Q \in SB$). Gọi $O$ là giao điểm hai đường chéo $AC$ và $BD$; $E = MN \cap AC$; $F = PQ \cap SO$; $R = SC \cap EF$. Khi đó thiết diện cần tìm là ngũ giác $MNPRQ$. Gọi $\omega$ là góc giữa $SA$ và $BD$. Đặt $x = \dfrac{AM}{AB}$ ($0 < x < 1$). Khi đó

$$MN = x \cdot BD, \quad MQ = (1 - x)SA, \quad \text{suy ra } S_{MNPQ} = MN \cdot MQ \cdot \sin\omega = x(1 - x) \cdot SA \cdot BD \cdot \sin\omega.$$

Mặt khác, $\dfrac{AE}{AC} = \dfrac{1}{2} \cdot \dfrac{AE}{AO} = \dfrac{1}{2} \cdot \dfrac{AM}{AB} = \dfrac{1}{2}x \Rightarrow \dfrac{RE}{SA} = \dfrac{EC}{AC} = 1 - \dfrac{x}{2} \Rightarrow RE = \left(1 - \dfrac{x}{2}\right)SA \Rightarrow RF = RE - EF = RE - MQ = \dfrac{x}{2}SA$. Lưu ý rằng góc giữa $RE$ và $PQ$ bằng $\omega$ nên

$$S_{PRQ} = \frac{1}{2} PQ \cdot RF \cdot \sin\omega = \frac{1}{2} MN \cdot RF \cdot \sin\omega = \frac{x^2}{4} SA \cdot BD \cdot \sin\omega.$$

Vậy $S_{MNPRQ} = S_{MNPQ} + S_{PRQ} = x\left(1 - \dfrac{3x}{4}\right) SA \cdot BD \cdot \sin\omega$ (\*).

Áp dụng bất đẳng thức Cauchy, ta có

$$\frac{3x}{4}\left(1 - \frac{3x}{4}\right) \le \frac{1}{4}\left(\frac{3x}{4} + 1 - \frac{3x}{4}\right)^2 = \frac{1}{4} \Rightarrow x\left(1 - \frac{3x}{4}\right) \le \frac{1}{3}.$$

Từ (\*) suy ra $S_{MNPRQ} \le \dfrac{1}{3} SA \cdot BD \cdot \sin\omega$. Đẳng thức xảy ra khi và chỉ khi $\dfrac{3x}{4} = 1 - \dfrac{3x}{4} \Leftrightarrow x = \dfrac{2}{3}$. Do đó diện tích thiết diện $MNPRQ$ lớn nhất bằng $\dfrac{1}{3} SA \cdot BD \cdot \sin\omega$, đạt được khi và chỉ khi $M$ thuộc đoạn $AB$ sao cho $\dfrac{MA}{MB} = 2$. $\square$

*Nhận xét.* Một số bạn xác định không đúng thiết diện tạo bởi mặt phẳng $(\alpha)$ và hình chóp $S.ABCD$, dẫn đến việc tìm vị trí điểm $M$ không chính xác. Các bạn có lời giải tốt đến từ Thái Nguyên, Yên Bái, Thanh Hóa, Nghệ An, Hà Tĩnh, Vĩnh Long, Long An. — *HỒ QUANG VINH*

---

### Bài T8/453

*Giải phương trình*

$$3\sin^3 x + 2\cos^3 x = 2\sin x + \cos x.$$

**Lời giải.** Nhận thấy nếu $\cos x = 0$ thì $\sin x = \pm 1$, phương trình không thỏa mãn.

Với $\cos x \ne 0$, chia cả hai vế của phương trình cho $\cos^3 x$ và thay $\dfrac{1}{\cos^2 x} = 1 + \tan^2 x$, ta được:

$$3\tan^3 x + 2 = 2\tan x \cdot \frac{1}{\cos^2 x} + \frac{1}{\cos^2 x}$$

$$\Leftrightarrow 3\tan^3 x + 2 = 2\tan x(1 + \tan^2 x) + 1 + \tan^2 x \Leftrightarrow \tan^3 x - \tan^2 x - 2\tan x + 1 = 0 \tag{1}$$

Xét hàm số $f(t) = t^3 - t^2 - 2t + 1$, liên tục trên $\mathbb{R}$. Ta có $f(-2) < 0$; $f(0) > 0$; $f(1) < 0$; $f(2) > 0$ nên tồn tại các giá trị $t_1, t_2, t_3$ thỏa mãn: $-2 < t_1 < 0 < t_2 < 1 < t_3 < 2$; $f(t_1) = f(t_2) = f(t_3) = 0$. Như vậy phương trình bậc ba $f(t) = 0$ có đúng ba nghiệm phân biệt thuộc $(-2; 2)$.

Đặt $\tan x = 2\cos y$ với $y \in (0; \pi)$, PT (1) trở thành:

$$8\cos^3 y - 4\cos^2 y - 4\cos y + 1 = 0 \Leftrightarrow 4\cos y(2\cos^2 y - 1) = 3 - 4\sin^2 y \tag{2}$$

Với $y \in (0; \pi)$, ta có $\sin y \ne 0$. Nhân hai vế của PT (2) với $\sin y$ và thay $2\cos^2 y - 1 = \cos 2y$ ta được:

$$4\sin y\cos y\cos 2y = 3\sin y - 4\sin^3 y \Leftrightarrow \sin 4y = \sin 3y$$

$$\Leftrightarrow \left[\begin{aligned} 4y &= 3y + 2k\pi \\ 4y &= \pi - 3y + 2k\pi \end{aligned}\right. \Leftrightarrow \left[\begin{aligned} y &= 2k\pi \\ y &= \frac{\pi}{7} + 2k \cdot \frac{\pi}{7} \end{aligned}\right. \quad (k \in \mathbb{Z}).$$

Vì $y \in (0; \pi)$ nên $y \in \left\{\dfrac{\pi}{7}; \dfrac{3\pi}{7}; \dfrac{5\pi}{7}\right\}$. Từ đó:

$$\left[\begin{aligned} \tan x &= 2\cos\frac{\pi}{7} \\ \tan x &= 2\cos\frac{3\pi}{7} \\ \tan x &= 2\cos\frac{5\pi}{7} \end{aligned}\right. \Leftrightarrow \left[\begin{aligned} x &= \arctan\left(2\cos\frac{\pi}{7}\right) + n\pi \\ x &= \arctan\left(2\cos\frac{3\pi}{7}\right) + n\pi \\ x &= \arctan\left(2\cos\frac{5\pi}{7}\right) + n\pi \end{aligned}\right. \quad (n \in \mathbb{Z}). \quad \square$$

*Nhận xét.* Cách giải phương trình dạng $a\sin^3 x + b\cos^3 x + c\sin x + d\cos x + e = 0$: nếu $\cos x \ne 0$, chia cả hai vế của phương trình cho $\cos^3 x$ và thay $\dfrac{1}{\cos^2 x} = 1 + \tan^2 x$, ta được một phương trình bậc ba của $\tan x$. Cái hay trong bài toán trên là chứng minh $\tan x \in (-2; 2)$ và đặt $\tan x = 2\cos y$ với $y \in (0; \pi)$, để được phương trình cơ bản $\sin 4y = \sin 3y$. Các bạn có lời giải tốt đến từ Hà Tĩnh, Long An, Cà Mau, Hưng Yên. — *NGUYỄN ANH DŨNG*

---

### Bài T9/453

*Tìm tất cả các cặp số nguyên dương $(a; b)$ thỏa mãn $4a + 1$ và $4b - 1$ nguyên tố cùng nhau và $a + b$ là ước của $16ab + 1$.*

**Lời giải.** Giả sử $(a, b)$ là cặp các số nguyên dương thỏa mãn bài toán, tức là $(4a + 1, 4b - 1) = 1$ và $16ab + 1 \;\vdots\; (a + b)$ (1). Ta có

$$(4a + 1)(4b + 1) = (16ab + 1) + 4(a + b) \;\vdots\; (a + b) \tag{2}$$

Chú ý $(4a + 1, 4b - 1) = 1$ và $(4a + 1) + (4b - 1) = 4(a + b) \;\vdots\; (a + b)$. Suy ra $(4a + 1, a + b) = 1$ (vì nếu hai số $4a + 1, a + b$ cùng chia hết cho số nguyên tố $p$ thì từ $(4a + 1) + (4b - 1) \;\vdots\; (a + b) \Rightarrow 4b - 1 \;\vdots\; p$, mâu thuẫn với $(4a + 1, 4b - 1) = 1$). Do đó từ (2) suy ra $4b + 1 \;\vdots\; (a + b)$ (3).

Ngược lại giả sử $(a; b)$ là cặp các số nguyên dương thỏa mãn (3). Từ (2) ta có $16ab + 1 \;\vdots\; (a + b)$. Ta thấy $(4a + 1, 4b - 1) = 1$ vì nếu hai số $4a + 1, 4b - 1$ cùng chia hết cho số nguyên tố $p \Rightarrow p$ là số nguyên tố lẻ. Ta lại có $(4a + 1) + (4b - 1) = 4(a + b) \Rightarrow (a + b) \;\vdots\; p \Rightarrow 4b + 1 \;\vdots\; (a + b) \;\vdots\; p$. Mâu thuẫn với $(4b + 1) - (4b - 1) = 2 \;\not\vdots\; p$.

Như vậy các số nguyên dương $a, b$ thỏa mãn (1), tức là (1) tương đương với (3). Chú ý $4b + 1$ lẻ và $4b + 1 < 4(a + b)$, ta suy ra

$$(3) \Leftrightarrow \left[\begin{aligned} 4b + 1 &= a + b \\ 4b + 1 &= 3(a + b) \end{aligned}\right. \Leftrightarrow \left[\begin{aligned} a &= 3b + 1 \\ b &= 3a - 1. \end{aligned}\right.$$

Vậy tất cả các số nguyên dương thỏa mãn bài toán là $(a, b) \in \{(3c + 1, c), (c, 3c - 1), c \in \mathbb{N}^*\}$. $\square$

*Nhận xét.* Đề bài này đã được đăng ở TH&amp;TT số 447, đáp án được đăng trên TH&amp;TT số 451. Vậy Tòa soạn xin không chấm điểm các lời giải gửi về lần này. Thành thật xin lỗi bạn đọc. — *TH&amp;TT*

---

### Bài T10/453

*Cho đa thức $P(x) = a_nx^n + \dots + a_1x + a_0$ ($a_n \ne 0; n \ge 2$) có các hệ số đều là số nguyên. Chứng minh rằng tồn tại vô số số nguyên $k$ sao cho $P(x) + k$ không phân tích được thành tích của hai đa thức hệ số nguyên với bậc lớn hơn $0$.*

**Lời giải.** *(Theo bạn Nguyễn Đức Thuận, 10 Toán, THPT chuyên Hùng Vương, Phú Thọ)*

Ta chọn $k = p - a_0$ với $p$ là số nguyên tố thỏa mãn $p > \displaystyle\sum_{i=1}^{n} |a_i|$. Vì có vô số số nguyên tố nên có vô số $k$ như vậy. Khi đó ta sẽ chứng minh $Q(x) = P(x) + k = a_nx^n + \dots + a_1x + p$ là bất khả quy trong $\mathbb{Z}[x]$. Trước hết nhận xét rằng: Nếu $\alpha$ là một nghiệm phức bất kỳ của $Q(x)$ thì $|\alpha| > 1$. Thật vậy nếu $|\alpha| \le 1$ thì

$$p = |a_n\alpha^n + \dots + a_1\alpha| \le |a_n| + \dots + |a_1|,$$

mâu thuẫn với cách chọn $p$. Giả sử trái lại $Q(x)$ là khả quy tức là $Q(x) = g(x)h(x)$ với $g(x), h(x) \in \mathbb{Z}[x]$ và $\deg g \ge 1, \deg h \ge 1$. Ta có $p = Q(0) = g(0)h(0)$. Vì $p$ là số nguyên tố nên suy ra $\left[\begin{aligned} |g(0)| &= 1 \\ |h(0)| &= 1. \end{aligned}\right.$

Giả sử $|g(0)| = 1$ và $g(x) = b_kx^k + \dots + b_1x \pm 1$ ($k \ge 1$). Gọi $z_1, z_2, \dots, z_k$ là các nghiệm của $g(x)$. Vì $Q(x) = g(x)h(x)$ nên $z_i$ ($i = 1, \dots, k$) cũng là nghiệm của $Q(x)$. Theo nhận xét $|z_i| > 1$ ($i = 1, \dots, k$) thành thử $|z_1\dots z_k| > 1$. Mặt khác theo định lý Viète ta lại có $|z_1\dots z_k| = \dfrac{1}{|b_k|} \le 1$, mâu thuẫn. Vậy $Q(x)$ phải là bất khả quy trên $\mathbb{Z}[x]$. $\square$

*Nhận xét.* Các bạn tham gia giải đều giải đúng với phương pháp như trên (dùng số phức). Ngoài bạn Thuận, các lời giải tốt đến từ Nghệ An, Hà Tĩnh, Yên Bái, Hà Nội, Đồng Nai, Nam Định. — *ĐẶNG HÙNG THẮNG*

---

### Bài T11/453

*Cho hàm $f: \mathbb{N} \to \mathbb{N}$ là toàn ánh và hàm $g: \mathbb{N} \to \mathbb{N}$ là đơn ánh thỏa mãn $f(n) \ge g(n), \forall n \in \mathbb{N}$. Chứng minh rằng $f(n) = g(n), \forall n \in \mathbb{N}$.*

**Lời giải.** *(theo đa số các bạn)* Nhận xét rằng nếu tồn tại $m \in \mathbb{N}$ để $f(m) \ne g(m)$ thì $f(m) > g(m)$. Khi đó, do tập $A := \{n \in \mathbb{N} : f(n) > g(n)\}$ là tập con khác rỗng của $\mathbb{N}$ nên tập $B := \{g(n) : n \in A\}$ cũng là tập con khác rỗng của $\mathbb{N}$. Do đó, tồn tại $m_0 = g(n_0) \in B$ là phần tử nhỏ nhất của $B$. Vì $f$ là toàn ánh nên tồn tại $n_1 \in \mathbb{N}$ sao cho $f(n_1) = m_0$. Từ $f(n_1) = m_0 = g(n_0) < f(n_0)$ suy ra $n_1 \ne n_0$ (\*). Theo giả thiết thì $f(n_1) \ge g(n_1)$.

- Nếu xảy ra $f(n_1) = g(n_1)$ thì $g(n_1) = m_0 = g(n_0)$ nên $n_1 = n_0$, mâu thuẫn với (\*).
- Nếu xảy ra $f(n_1) > g(n_1)$ thì $g(n_1) \in B$ nên $g(n_1) < m_0 = g(n_0)$, trái với giả thiết $m_0$ là phần tử nhỏ nhất của $B$.

Kết luận: Vậy ta luôn có $f(n) = g(n), \forall n \in \mathbb{N}$. $\square$

*Nhận xét.* Các bạn có lời giải đúng đến từ Bắc Ninh, Bình Định, Gia Lai, Lào Cai, Hà Nội, Hà Tĩnh, Nam Định, Nghệ An, Quảng Bình, Thanh Hóa. — *NGUYỄN VĂN MẬU*

---

### Bài T12/453

*Cho tam giác $ABC$ nội tiếp đường tròn $(O)$. $M, N$ là hai điểm cố định trên $(O)$ sao cho $MN \parallel BC$. $P$ là một điểm di chuyển trên đường thẳng $AM$. Đường thẳng qua $P$ song song với $BC$ cắt $CA, AB$ lần lượt tại $E, F$. Đường tròn ngoại tiếp tam giác $NEF$ cắt đường tròn $(O)$ tại $Q$ khác $N$. Chứng minh rằng đường thẳng $PQ$ luôn đi qua một điểm cố định khi $P$ di chuyển.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/457/figures/fig-08-t12.svg' | relative_url }}" alt="Hình vẽ Bài T12/453">
  <figcaption>Hình vẽ Bài T12/453</figcaption>
</figure>

Gọi $R, S$ theo thứ tự là giao điểm thứ hai của $FN, PQ$ và $(O)$; $\Delta$ là đường thẳng qua $O$ vuông góc với $BC$. Vì $FE \parallel MN$ và $A, R, M, N$ cùng thuộc $(O)$ nên

$$(FR, FP) \equiv (RN, FE) \equiv (RN, MN) \equiv (RA, MA) \equiv (AR, AP) \pmod{\pi}.$$

Ta có $E, R, P, A$ cùng thuộc một đường tròn. Chú ý rằng $A, B, C, M, N$ cùng thuộc $(O)$ và $\Delta$ là trục đối xứng của hình thang cân $BCNM$, suy ra

$$(RP, RC) \equiv (RP, RF) + (RN, RC) \equiv (AP, AF) + (RN, RC) \equiv (AM, AB) + (BN, BC) \equiv (CM, CB) + (CB, CM) \equiv (CM, CM) \equiv 0 \pmod{\pi}.$$

Do đó $R, P, C$ thẳng hàng. Chú ý rằng $C, R, Q, N$ cùng thuộc $(O)$ và $N, F, Q, E$ cùng thuộc một đường tròn, suy ra

$$(CP, CQ) \equiv (CR, CQ) \equiv (NR, NQ) \equiv (NF, NQ) \equiv (EF, EQ) \equiv (EP, EQ) \pmod{\pi}.$$

Do đó $P, Q, E, C$ cùng thuộc một đường tròn. Chú ý rằng $BC \parallel EP$ và $A, S, C, Q$ cùng thuộc một đường tròn, suy ra

$$(AS, BC) \equiv (AS, QS) + (QP, EP) \equiv (AC, QC) + (QC, EC) \equiv (AC, EC) \equiv 0 \pmod{\pi}.$$

Điều đó có nghĩa là $AS \parallel BC$. Vậy $PQ$ luôn đi qua một điểm cố định là điểm $S$. $\square$

*Nhận xét.* 1) Khá nhiều bạn tham gia giải bài toán này. Vì không sử dụng góc định hướng nên lời giải của một số bạn không chuẩn (với hình vẽ này thì lời giải đúng, nhưng với hình vẽ khác thì lời giải sai). 2) Một số bạn có lời giải tốt đến từ Yên Bái, Thanh Hóa, Hà Tĩnh, Quảng Bình, Đà Nẵng, Bình Định, Nghệ An, Hà Nội. — *NGUYỄN MINH HÀ*

---

### Bài L1/453

*Cho 4 viên bi hình cầu đồng chất, cùng kích thước và được chế tạo chính xác. Sắp xếp chúng thành một khối đôi một tiếp xúc nhau trên một mặt bàn phẳng. Xác định $\mu_1, \mu_2$ lần lượt là hệ số ma sát giữa các viên bi và giữa bi với mặt bàn để cơ hệ có thể duy trì trạng thái cân bằng ban đầu.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/457/figures/fig-08-l1.svg' | relative_url }}" alt="Hình vẽ Bài L1/453">
  <figcaption>Hình vẽ Bài L1/453</figcaption>
</figure>

Gọi $A, B, C$ và $D$ lần lượt là tâm các viên bi đã cho, suy ra $ABCD$ là một tứ diện đều cạnh $2R$. Giải phóng liên kết cho các viên bi, lần lượt khảo sát các viên bi tâm $A$ và $B$, ta được:

$$\begin{cases}
\sum F_y^A = 3(N_1\cos\alpha + f_1\sin\alpha) - mg = 0 & (1) \\
\sum F_y^B = N_1\cos\alpha + f_1\sin\alpha + mg - N_2 = 0 & (2) \\
\sum F_x^B = f_1\cos\alpha + f_2 - N_1\sin\alpha = 0 & (3) \\
\sum M_z^B = -f_1 \times R + f_2 \times R = 0 & (4)
\end{cases}$$

Mặt khác, khảo sát các điểm tiếp xúc của bi với mặt bàn, nhận thấy tổng trọng lực phân phối đều cho 3 điểm đó, ta có:

$$3N_2 = 4mg \to N_2 = \frac{4}{3}mg \tag{5}$$

Từ (1), (2), (3), (4) và (5), suy ra:

$$\begin{cases}
f_1 = f_2 = \dfrac{1}{3(\sqrt{2} + \sqrt{3})}mg \\[6pt]
N_1 = \dfrac{1}{3}mg \\[6pt]
N_2 = \dfrac{4}{3}mg
\end{cases} \tag{*}$$

Để cơ hệ có thể duy trì trạng thái cân bằng ban đầu khi ma sát ở các mặt tiếp xúc đang còn ở trạng thái nghỉ, nghĩa là:

$$\begin{cases} f_1 \le N_1\mu_1 \\ f_2 \le N_2\mu_2 \end{cases} \Rightarrow \begin{cases} \mu_1 \ge \dfrac{1}{\sqrt{2} + \sqrt{3}} \\[6pt] \mu_2 \ge \dfrac{1}{4(\sqrt{2} + \sqrt{3})} \end{cases} \quad (\text{theo } (*))$$

là điều kiện cần xác định. $\square$

*Nhận xét.* Các bạn có lời giải đúng: Nguyễn Đắc Nam (Bắc Ninh), Phạm Ngọc Nam (Nam Định). — *NGUYỄN XUÂN QUANG*

---

### Bài L2/453

*Hai bản tụ điện đặt trong không khí có cùng diện tích $S$, có thể chuyển động không ma sát dọc theo một sợi dây cách điện nằm ngang xuyên qua tâm của chúng. Bản 1 có khối lượng $m$, điện tích $Q$, còn bản 2 có khối lượng $2m$, điện tích $-2Q$. Ban đầu hai bản được giữ cách nhau một khoảng $3d$ ($d$ rất nhỏ so với kích thước các bản).*

*1. Xác định năng lượng điện trường giữa hai bản tụ điện.*

*2. Ở một thời điểm nào đó, người ta buông hai bản ra. Xác định vận tốc của mỗi bản khi chúng cách nhau một khoảng $d$.*

**Lời giải.** 1) Cường độ điện trường tổng cộng trong tụ điện là:

$$E = E_1 + E_2 = \frac{Q}{2\varepsilon_0 S} + \frac{2Q}{2\varepsilon_0 S} = \frac{3Q}{2\varepsilon_0 S}.$$

Năng lượng điện trường giữa hai bản tụ là:

$$W_1 = \frac{1}{2}\varepsilon_0 E^2 V_1 = \frac{1}{2}\varepsilon_0\left(\frac{3Q}{2\varepsilon_0 S}\right)^2 S \cdot 3d = \frac{27Q^2 d}{8\varepsilon_0 S}. \tag{1}$$

2) Khi hai bản cách nhau một khoảng $d$, gọi $v_1, v_2$ là vận tốc của hai bản, ta có:

$$mv_1 + 2mv_2 = 0 \Rightarrow v_1 = -2v_2. \tag{2}$$

Năng lượng điện trường bên trong tụ khi đó là:

$$W_2 = \frac{1}{2}\varepsilon_0 E^2 S d = \frac{9Q^2 d}{8\varepsilon_0 S}. \tag{3}$$

Cường độ điện trường bên ngoài tụ điện là:

$$E_n = E_2 - E_1 = \frac{Q}{2\varepsilon_0 S}.$$

Khi hai bản cách nhau một khoảng $d$, thể tích bên ngoài tụ điện tăng một lượng là: $\Delta V = S \cdot 2d$. Năng lượng điện trường bên ngoài tụ tăng thêm một lượng:

$$\Delta_W = \frac{1}{2}\varepsilon_0 E_n^2 \Delta V = \frac{Q^2 d}{4\varepsilon_0 S}. \tag{4}$$

Áp dụng định luật bảo toàn năng lượng ta có:

$$W_1 - W_2 = \frac{mv_1^2}{2} + \frac{2mv_2^2}{2} + \Delta_W. \tag{5}$$

Từ (1), (2), (3), (4), (5) suy ra:

$$v_1 = 2Q\sqrt{\frac{2d}{3\varepsilon_0 Sm}} \quad \text{và} \quad v_2 = -Q\sqrt{\frac{2d}{3\varepsilon_0 Sm}}. \quad \square$$

*Nhận xét.* Chúc mừng ba bạn có lời giải đúng: Nguyễn Đắc Nam (Bắc Ninh), Phạm Ngọc Nam (Nam Định), Phạm Văn Sơn (Bình Phước). — *ĐINH THÁI QUỲNH*
