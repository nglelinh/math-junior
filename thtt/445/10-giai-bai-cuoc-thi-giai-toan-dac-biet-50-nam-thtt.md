---
layout: thtt_article
title: "Giải bài Cuộc thi giải toán đặc biệt kỉ niệm 50 năm Tạp chí TH&TT (T3/THCS, T4/THCS, T3/THPT, T4/THPT)"
slug: "10-giai-bai-cuoc-thi-giai-toan-dac-biet-50-nam-thtt"
section: "Giải bài Cuộc thi giải toán đặc biệt"
author: "Đặng Hùng Thắng, Nguyễn Minh Hà, Nguyễn Minh Đức, Hồ Quang Vinh"
issue: 445
month: "07"
year: 2014
magazine_pages: "24–26"
pages: "24–26"
lang: vi
permalink: /thtt/445/10-giai-bai-cuoc-thi-giai-toan-dac-biet-50-nam-thtt/
---

## T3/THCS

*Giải hệ phương trình:*

$$\begin{cases} x^3 + y^3 = x^2 + xy + y^2 & (1) \\ \sqrt{6x^2 y^2 - x^4 - y^4} = \dfrac{13}{4}(x + y) - 2xy - \dfrac{3}{4}. & (2) \end{cases}$$

**Lời giải** *(Của bạn Lê Phước Định, THCS Hội An, Quảng Nam)*.

Dễ thấy $x = y = 0$ không phải là nghiệm. Do đó $x^2 - xy + y^2 = \left(x - \dfrac{y}{2}\right)^2 + \dfrac{3y^2}{4} > 0$.

Từ (1) suy ra:

$$x + y = \frac{x^2 + xy + y^2}{x^2 - xy + y^2} = 3 - \frac{2(x - y)^2}{x^2 - xy + y^2} = \frac{1}{3} + \frac{2(x + y)^2}{3(x^2 - xy + y^2)}. \tag{3}$$

Từ (3) suy ra $\dfrac{1}{3} \le x + y \le 3$ (*).

Lại có $\sqrt{6x^2 y^2 - x^4 - y^4} = \sqrt{4x^2 y^2 - (x^2 - y^2)^2} \le 2|xy|$ (4). Từ (2) và (4) suy ra:

$$\frac{13}{4}(x + y) - 2xy - \frac{3}{4} \le 2|xy|. \tag{5}$$

Nếu $xy < 0$ thì từ (5) ta có $\dfrac{13}{4}(x + y) - 2xy - \dfrac{3}{4} \le -2xy \implies x + y \le \dfrac{3}{13} < \dfrac{1}{3}$, trái với (*). Suy ra $xy \ge 0$. Từ (5) ta có:

$$\frac{13}{4}(x + y) - 2xy - \frac{3}{4} \le 2xy \Leftrightarrow \frac{13(x + y) - 3}{4} \le 4xy = (x + y)^2 - (x - y)^2 \le (x + y)^2$$
$$\implies (x + y - 3)\left(x + y - \frac{1}{4}\right) \ge 0.$$

Do $x + y \ge \dfrac{1}{3} > \dfrac{1}{4}$ nên suy ra $x + y \ge 3$. Đẳng thức xảy ra khi $\begin{cases} xy > 0 \\ x = y \\ x + y = 3 \end{cases} \implies x = y = \dfrac{3}{2}$.

Thử lại ta thấy $(x; y) = \left(\dfrac{3}{2}; \dfrac{3}{2}\right)$ là nghiệm của HPT đã cho. Vậy HPT có nghiệm duy nhất $(x; y) = \left(\dfrac{3}{2}; \dfrac{3}{2}\right)$. $\square$

**Nhận xét.** Các bạn có lời giải tốt: *Đặng Quang Anh* (Thanh Hóa), *Trần Nguyễn Đức Thọ* (Hà Tĩnh), *Phan Trần Hướng* (Quảng Bình), *Nguyễn Bảo Trân* (Bình Định). — *ĐẶNG HÙNG THẮNG*

---

## T4/THCS

*Cho tam giác $ABC$, $(O)$, $(I)$ và $I_a$ theo thứ tự là đường tròn ngoại tiếp, đường tròn nội tiếp và tâm đường tròn bàng tiếp đối diện đỉnh $A$ của tam giác. Gọi $D$ là tiếp điểm của $(I)$ với $BC$; $P$ là trung điểm cung $\widehat{BAC}$ của $(O)$ và $PI_a$ lại cắt $(O)$ tại $K$. Chứng minh rằng $\widehat{DAI} = \widehat{KAI}$.*

**Lời giải.** Gọi $M$ là giao điểm của $PO$ và $BC$; $N$ là giao điểm thứ hai của $PO$ và $(O)$; $F$ là tiếp điểm của $(I)$ và $AB$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/445/figures/t4-thcs-50nam.svg' | relative_url }}" alt="Hình vẽ giải bài T4/THCS">
  <figcaption>Hình vẽ giải Bài T4/THCS</figcaption>
</figure>

Dễ thấy $\widehat{IBI_a} = 90^\circ = \widehat{ICI_a}$ và $NI = NB = NC$. Do đó $NI = NI_a = NB = NC$. Nói cách khác tứ giác $IBI_aC$ nội tiếp đường tròn $(N)$.

Vì $NM \parallel ID$; $NI_a \equiv IA$ nên $\widehat{MNI_a} = \widehat{DIA}$. Vì $\widehat{NMB} = 90^\circ = \widehat{IFA}$; $\widehat{NBM} = \dfrac{1}{2}\widehat{BAC} = \widehat{IAF}$ nên $\triangle MNB \sim \triangle FIA$. Kết hợp với $ID = FI; NB = NI_a$ suy ra:

$$\frac{NM}{ID} = \frac{NM}{FI} = \frac{NB}{IA} = \frac{NI_a}{IA}.$$

Vậy $\triangle NMI_a \sim \triangle IDA$ (1).

Vì $NB = NI_a$; $\widehat{NBP} = 90^\circ$; $BM \perp NP$ nên $NI_a^2 = NB^2 = NM \cdot NP$. Do đó $NI_a$ tiếp xúc với đường tròn $(I_aMP)$ (2).

Từ (1) và (2) với chú ý rằng $I_aP \equiv KP; AN \equiv AI$ suy ra:

$$\widehat{DAI} = \widehat{MI_aN} = \widehat{I_aPN} = \widehat{KPN} = \widehat{KAN} = \widehat{KAI}. \quad \square$$

**Nhận xét.** Bài toán này khó, chỉ có ba bạn tham gia giải: *Lê Phước Định* (Quảng Nam), *Đặng Quang Anh* và *Lê Quang Dũng* (Thanh Hóa). — *NGUYỄN MINH HÀ*

---

## T3/THPT

*Dãy các số thực dương $\{a_n\}_{n=0}^\infty$ thỏa mãn $a_{n+1} = \dfrac{2}{a_n + a_{n-1}}$ với $n = 1, 2, 3, \dots$. Chứng minh rằng tồn tại các số thực $s, t$ mà $s \le a_n \le t$ với $n = 0, 1, 2, \dots$.*

**Lời giải.** Đặt $t = \max\left\{a_0, a_1, \dfrac{1}{a_0}, \dfrac{1}{a_1}\right\}$. Ta có $\dfrac{1}{t} = \min\left\{a_0, a_1, \dfrac{1}{a_0}, \dfrac{1}{a_1}\right\}$. Ta sẽ chứng minh bằng quy nạp theo $n = 1, 2, 3, \dots$:

$$\frac{1}{t} \le a_i \le t \quad \text{với } i = n - 1; \; i = n. \tag{*}$$

Với $n = 1$, khẳng định (*) đúng theo cách xác định của $t$. Giả sử khẳng định (*) đã đúng với $n = k$, tức là $\dfrac{1}{t} \le a_{k-1}, a_k \le t$. Ta chứng minh khẳng định (*) cũng đúng với $n = k + 1$. Thật vậy:

$$a_{k+1} = \frac{2}{a_k + a_{k-1}} \le \frac{2}{\dfrac{1}{t} + \dfrac{1}{t}} = t, \qquad a_{k+1} = \frac{2}{a_k + a_{k-1}} \ge \frac{2}{t + t} = \frac{1}{t}.$$

Khẳng định (*) đã được chứng minh. Như vậy $s \le a_n \le t \; \forall n \ge 0$, trong đó $s = \dfrac{1}{t}$. $\square$

**Nhận xét.** Có 5 bạn gửi lời giải về Tòa soạn và tất cả các bạn đều giải đúng: *Lương Thế Sơn* (Hải Phòng), *Nguyễn Hồng Đăng* (Nam Định), *Nguyễn Văn Thế*, *Trần Hậu Mạnh Cường* (Hà Tĩnh), *Đỗ Nguyễn Vĩnh Huy* (TP. Hồ Chí Minh). — *NGUYỄN MINH ĐỨC*

---

## T4/THPT

*Cho tam giác $ABC$ ($AC > AB$). Các đường cao $BB'$ và $CC'$ của tam giác cắt nhau tại $H$. Gọi $M, N$ theo thứ tự là trung điểm của $BC', CB'$. $MH$ cắt đường tròn ngoại tiếp tam giác $CHB'$ tại $I$; $NH$ cắt đường tròn ngoại tiếp tam giác $BHC'$ tại $J$. Giả sử $P$ là trung điểm của cạnh $BC$, chứng minh rằng $AP \perp IJ$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/445/figures/t4-thpt-50nam.svg' | relative_url }}" alt="Hình vẽ giải bài T4/THPT">
  <figcaption>Hình vẽ giải Bài T4/THPT</figcaption>
</figure>

**Bổ đề (Định lí Brocard).** *Cho tứ giác $ABCD$ nội tiếp đường tròn $(O, R)$. Gọi $E, F, H$ lần lượt là giao điểm của $AB$ và $CD$; $BC$ và $AD$; $AC$ và $BD$. Khi đó $O$ là trực tâm của tam giác $EFH$.*

*Chứng minh bổ đề.* Giả sử đường tròn $(AFB)$ cắt đoạn $EF$ tại $G$. Khi đó dễ chứng minh $EGBC, FGDC$ là các tứ giác nội tiếp. Từ đó

$$EF^2 = EG \cdot EF + FG \cdot FE = EC \cdot ED + FB \cdot FC = \mathcal{P}_{E/(O)} + \mathcal{P}_{F/(O)} = EO^2 - R^2 + FO^2 - R^2 = EO^2 + FO^2 - 2R^2. \tag{1}$$

Cũng có $EH^2 = EO^2 + HO^2 - 2R^2$ (2). Từ (1) và (2) suy ra $EF^2 - EH^2 = FO^2 - HO^2 \Leftrightarrow EF^2 - FO^2 = EH^2 - HO^2 \implies FH \perp EO$. Chứng minh tương tự ta cũng có $EH \perp FO$. Do đó $O$ là trực tâm của tam giác $EFH$ (đpcm).

**Trở lại bài toán.** Đặt $k = \dfrac{HB}{HC}$ và gọi $d$ là đường thẳng chứa đường phân giác trong của $\widehat{BHC}$. Xét phép đồng dạng $\mathcal{H}(H, k) \circ S_d$ (trong đó $\mathcal{H}(H, k)$ là phép vị tự tâm $H$, tỉ số $k$; $S_d$ là phép đối xứng qua đường thẳng $d$). Ta thấy:

$$\mathcal{H}(H, k) \circ S_d: H \mapsto H; \; B \mapsto C; \; B' \mapsto C'.$$

Do đó $\mathcal{H}(H, k) \circ S_d: M \mapsto N$; $(BHC') \mapsto (CHB')$; $HM \mapsto HN$. Từ đó $\mathcal{H}(H, k) \circ S_d: J \mapsto I$.

Vậy do $\mathcal{H}(H, k) \circ S_d: J \mapsto I; \; M \mapsto N$ nên dễ thấy $\overline{HM} \cdot \overline{HI} = \overline{HN} \cdot \overline{HJ}$, suy ra bốn điểm $M, N, I, J$ cùng nằm trên một đường tròn (3).

Giả sử $F$ là giao điểm của $B'C'$ với $BC$; $FH$ cắt $AB, AC$ theo thứ tự tại $X, Y$. Khi đó, do $(AXC'B) = (AYB'C) = -1$, với chú ý rằng $M, N$ lần lượt là trung điểm của $BC'$ và $CB'$, theo hệ thức Maclaurin ta có:

$$\overline{AC'} \cdot \overline{AB} = \overline{AX} \cdot \overline{AM}; \qquad \overline{AB'} \cdot \overline{AC} = \overline{AY} \cdot \overline{AN}.$$

Vì $\overline{AC'} \cdot \overline{AB} = \overline{AB'} \cdot \overline{AC}$ nên $\overline{AX} \cdot \overline{AM} = \overline{AY} \cdot \overline{AN}$. Từ đó bốn điểm $M, X, Y, N$ cùng nằm trên một đường tròn (4).

Từ (3) và (4) suy ra $XY \parallel IJ$. Rõ ràng theo định lí Brocard thì $AP \perp FH$ hay $AP \perp XY$. Do đó $AP \perp IJ$, ta có đpcm. $\square$

**Nhận xét.** 1. Một số bạn đã chỉ ra $AP$ là đường trung trực của đoạn $IJ$. 2. Các bạn có lời giải tốt hơn cả ở Hải Phòng, Phú Thọ, Nghệ An, Hà Tĩnh, Ninh Thuận. — *HỒ QUANG VINH*
