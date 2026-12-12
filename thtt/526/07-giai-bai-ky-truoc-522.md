---
layout: thtt_article
title: "Giải bài kỳ trước (Số 522)"
slug: "07-giai-bai-ky-truoc-522"
section: "Giải bài kỳ trước"
author: "Ban Biên tập và các tác giả"
issue: 526
month: 4
year: 2021
magazine_pages: "25–33"
pages: "25–33"
lang: vi
permalink: /thtt/526/07-giai-bai-ky-truoc-522/
---

<figure class="thtt-fig thtt-sec-banner">
  <img src="{{ '/public/thtt/526/photos/sec-giai-bai-ky-truoc.webp' | relative_url }}" alt="Giải bài kỳ trước">
</figure>

## Bài T1/522

**Đề bài.** Chứng tỏ rằng với mọi $n \in \mathbb{N}$, ta có $4^{2^n} + 2^{2^n} + 1$ chia hết cho $7$.

**Lời giải.** Chú ý rằng với các số nguyên $h, k$ tùy ý:
1. $(3h + 1)(3k + 1) = 3s + 1$ và $(7h + 1)(7k + 1) = 7s + 1$ ($s \in \mathbb{Z}$);
2. $(3h - 1)(3k - 1) = 3s + 1$ ($s \in \mathbb{Z}$);
3. $(3h + 1)(3k - 1) = 3s + 2$ ($s \in \mathbb{Z}$).

Từ đó $(3k - 1)^{2m} = 3u + 1$ và $(3k - 1)^{2m+1} = 3v + 2$ ($u, v \in \mathbb{Z}$). Suy ra nếu $n$ chẵn thì $2^n = (3 - 1)^n = 3u + 1$ (với $n = 0$ cũng có $2^0 = 1$), còn nếu $n$ lẻ thì $2^n = 3v + 2$.

Đặt $T = 4^{2^n} + 2^{2^n} + 1$.
- Nếu $n$ chẵn:
  $$T = 4^{3u+1} + 2^{3u+1} + 1 = 4 \cdot 64^u + 2 \cdot 8^u + 1 = 4(7\cdot 9 + 1)^u + 2(7 + 1)^u + 1 = 4(7s + 1) + 2(7t + 1) + 1 = 7(4s + 2t + 1) \mathrel{\vdots} 7.$$
- Nếu $n$ lẻ:
  $$T = 4^{3v+2} + 2^{3v+2} + 1 = 16 \cdot 64^v + 4 \cdot 8^v + 1 = 16(7s + 1) + 4(7t + 1) + 1 = 7(16s + 4t + 3) \mathrel{\vdots} 7.$$

Vậy $4^{2^n} + 2^{2^n} + 1 \mathrel{\vdots} 7$ với mọi $n \in \mathbb{N}$.

*Nhận xét (Nguyễn Việt Hải):* Lưu ý rằng $4^{2^n}$ khác $16^n$. Tòa soạn tuyên dương các bạn học sinh lớp 6 từ Phú Thọ, Hà Nội và Nghệ An đã gửi lời giải đúng.

---

## Bài T2/522

**Đề bài.** Cho tam giác $ABC$ có ba góc nhọn ($AB < AC$), đường cao $AD$. Vẽ các điểm $M$ và $N$ sao cho $AB$ là đường trung trực của $MD$, $AC$ là đường trung trực của $ND$. $MN$ cắt $AB$ tại $E$ và cắt $AC$ tại $F$. $BF$ và $CE$ cắt nhau tại $H$. Gọi $I, K, O$ theo thứ tự là trung điểm của các đoạn thẳng $BH, CH$ và $BC$. Chứng minh:
$$\widehat{EIF} = \widehat{EKF} = \widehat{EDF} = \widehat{EOF}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/526/figures/fig-07-t2.svg' | relative_url }}" alt="Hình vẽ bài T2/522">
  <figcaption>Hình vẽ minh họa bài T2/522.</figcaption>
</figure>

**Lời giải.** Do $AB$ là đường trung trực của $MD$ và $E \in AB$ nên $\triangle EMD$ cân tại $E$ và $EB$ là phân giác của $\widehat{MED}$. Tương tự, $FC$ là phân giác của $\widehat{NFD}$.

Tam giác $DEF$ có $EB$ và $FC$ là hai phân giác ngoài cắt nhau tại $A$, nên $DA$ là phân giác trong của $\widehat{EDF}$. Lại có $AD \perp BC$ nên $DC$ là phân giác ngoài của $\triangle DEF$.

Tam giác $DEF$ có $DC$ và $FC$ là hai phân giác ngoài cắt nhau tại $C$, nên $EC$ là phân giác trong của $\widehat{FED}$, suy ra $\widehat{CEB} = 90^\circ$. Tương tự $BF \perp AC$, do đó $H$ là trực tâm của $\triangle ABC$.

Vì $AB, AC$ lần lượt là đường trung trực của $MD, ND$ nên $AM = AN = AD$, $\widehat{ADE} = \widehat{AME}$, $\widehat{ADF} = \widehat{ANF}$ và $\widehat{MAN} = 2\widehat{BAC}$. Suy ra:
$$\widehat{EDF} = \widehat{ADE} + \widehat{ADF} = \widehat{AME} + \widehat{ANF} = 180^\circ - \widehat{MAN} = 180^\circ - 2\widehat{BAC} \quad (1).$$

Tam giác $BEH$ vuông tại $E$ có trung tuyến $EI$ ứng với cạnh huyền nên $EI = IB$, suy ra $\widehat{EIF} = 2\widehat{EBF}$. Tương tự $\widehat{EKF} = 2\widehat{ECF}$. Mà $\widehat{EBF} = \widehat{ECF}$ (góc có cạnh tương ứng vuông góc) nên $\widehat{EIF} = \widehat{EKF}\ (2)$.

Mặt khác, $OE = OB = OC = OF$ nên:
$$\widehat{EOF} = 180^\circ - (\widehat{EOB} + \widehat{FOC}) = 180^\circ - \left[(180^\circ - 2\widehat{ABC}) + (180^\circ - 2\widehat{ACB})\right] = 2(\widehat{ABC} + \widehat{ACB}) - 180^\circ = 180^\circ - 2\widehat{BAC} \quad (3).$$

Từ $(1), (2), (3)$ và chú ý $2\widehat{EBF} = 2(90^\circ - \widehat{BAC}) = 180^\circ - 2\widehat{BAC}$, ta có $\widehat{EIF} = \widehat{EKF} = \widehat{EDF} = \widehat{EOF}$ (đpcm).

*Nhận xét (Phạm Thị Bạch Ngọc):* Bài toán vận dụng linh hoạt kiến thức hình học lớp 7; nhiều bạn từ Hà Nội, Vĩnh Phúc, Bình Định, Quảng Trị, Quảng Ngãi có lời giải tốt.

---

## Bài T3/522

**Đề bài.** Cho các tập hợp $A = \{x \in \mathbb{N} : x = 3k + 2,\ k \in \mathbb{N},\ k \le 668\}$, $B = \{x \in \mathbb{N} : x = 5k + 1,\ k \in \mathbb{N},\ k \le 668\}$, và $C = A \cap B$. Hỏi tập hợp $C$ có bao nhiêu phần tử?

**Lời giải.** Ta cần giải phương trình Diophantus:
$$x = 3k_1 + 2 = 5k_2 + 1 \quad (0 \le k_1, k_2 \le 668).$$
Cộng thêm $4$ vào hai vế: $x + 4 = 3k_1 + 6 = 5k_2 + 5$, nên $x + 4$ là bội chung của $3$ và $5$, tức là $x + 4 = 15k \Leftrightarrow x = 15k - 4$. Thay vào điều kiện:
- $0 \le k_1 = 5k - 2 \le 668 \Rightarrow 1 \le k \le 134$;
- $0 \le k_2 = 3k - 1 \le 668 \Rightarrow 1 \le k \le 223$.

Giao hai điều kiện được $1 \le k \le 134$. Vậy tập hợp $C$ có $134$ phần tử.

*Nhận xét (Vũ Đình Hòa):* Nhiều bạn ở Phú Thọ, Nghệ An, Hà Nội, Điện Biên, Hưng Yên có đáp số đúng.

---

## Bài T4/522

**Đề bài.** Cho tam giác $ABC$ vuông tại $A$ có $\widehat{B} = 60^\circ$, đường cao $AH$. Gọi $I$ là trung điểm cạnh $AB$. Trên tia $IH$ lấy điểm $K$ sao cho $BK = BA$. Tính số đo góc $\widehat{BKC}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/526/figures/fig-07-t4.svg' | relative_url }}" alt="Hình vẽ bài T4/522">
  <figcaption>Hình vẽ minh họa bài T4/522.</figcaption>
</figure>

**Lời giải.** Theo hệ thức lượng trong tam giác vuông $ABC$ có $BA^2 = BH \cdot BC$. Vì $BK = BA$ nên:
$$BK^2 = BH \cdot BC \Leftrightarrow \frac{BK}{BC} = \frac{BH}{BK}.$$
Suy ra $\triangle BKH \sim \triangle BCK$ (c.g.c), dẫn tới $\widehat{BHK} = \widehat{BKC}\ (1)$.

Mặt khác, $\triangle AHB$ vuông tại $H$ có trung tuyến $HI$ nên $IB = IH$. Kết hợp $\widehat{IBH} = 60^\circ$ suy ra $\triangle BIH$ đều, do đó $\widehat{IHB} = 60^\circ \Rightarrow \widehat{BHK} = 180^\circ - 60^\circ = 120^\circ\ (2)$.

Từ $(1)$ và $(2)$ suy ra $\widehat{BKC} = 120^\circ$.

*Nhận xét (Nguyễn Thanh Hồng):* Tòa soạn khen ngợi các bạn học sinh đến từ Nghệ An, Hưng Yên và Quảng Trị có lời giải ngắn gọn, chính xác.

---

## Bài T5/522

**Đề bài.** Cho ba số thực $a, b, c$ sao cho $ab \ne 0$ và thỏa mãn $2a(a^2 + b^2) = bc$ và $b(a^2 + 15b^2) = 6ac$. Tính giá trị biểu thức:
$$P = \frac{a^4 + 6a^2b^2 + 15b^4}{15a^4 + b^4}.$$

**Lời giải.** Do $ab \ne 0$, nhân hai phương trình giả thiết tương ứng với $6a$ và $b$:
$$\begin{cases} 12a^2(a^2 + b^2) = 6abc \\ b^2(a^2 + 15b^2) = 6abc \end{cases} \Rightarrow 12a^2(a^2 + b^2) = b^2(a^2 + 15b^2)$$
$$\Leftrightarrow 12a^4 + 11a^2b^2 - 15b^4 = 0 \Leftrightarrow (3a^2 + 5b^2)(4a^2 - 3b^2) = 0.$$
Vì $3a^2 + 5b^2 > 0$ nên $4a^2 - 3b^2 = 0 \Leftrightarrow \dfrac{a^2}{b^2} = \dfrac{3}{4}$. Chia cả tử và mẫu của $P$ cho $b^4 \ne 0$:
$$P = \frac{\left(\dfrac{a^2}{b^2}\right)^2 + 6\cdot\dfrac{a^2}{b^2} + 15}{15\cdot\left(\dfrac{a^2}{b^2}\right)^2 + 1} = \frac{\dfrac{9}{16} + 6\cdot\dfrac{3}{4} + 15}{15\cdot\dfrac{9}{16} + 1} = \frac{321}{151}.$$

*Nhận xét (Nguyễn Anh Dũng):* Mấu chốt của bài toán là rút ra tỉ số $\dfrac{a^2}{b^2} = \dfrac{3}{4}$. Nhiều bạn ở Phú Thọ, Nghệ An, Hưng Yên, Hà Nội có lời giải tốt.

---

## Bài T6/522

**Đề bài.** Giải hệ phương trình:
$$\begin{cases} x^2 + y^2 = 9 & (1) \\ \sqrt{5 - x} + \sqrt{23 + x - 6y} = 2\sqrt{5} & (2). \end{cases}$$

**Lời giải.** Điều kiện: $x \le 5$ và $23 + x - 6y \ge 0\ (*)$. Bình phương hai vế của $(2)$:
$$(2) \Leftrightarrow 5 - x + 2\sqrt{5 - x}\sqrt{23 + x - 6y} + 23 + x - 6y = 20 \Leftrightarrow \sqrt{5 - x}\sqrt{23 + x - 6y} = 3y - 4 \quad (3).$$
Với điều kiện $3y - 4 \ge 0 \Leftrightarrow y \ge \dfrac{4}{3}\ (**)$, bình phương hai vế của $(3)$:
$$(5 - x)(23 + x - 6y) = 9y^2 - 24y + 16 \Leftrightarrow 9y^2 + x^2 - 6xy + 18x + 6y - 99 = 0$$
$$\Leftrightarrow 10(x^2 + y^2 - 9) - (3x + y - 3)^2 = 0 \quad (4).$$
Kết hợp với $(1)$ suy ra $(3x + y - 3)^2 = 0 \Leftrightarrow y = 3 - 3x$. Thay vào $(1)$:
$$x^2 + (3 - 3x)^2 = 9 \Leftrightarrow 10x^2 - 18x = 0 \Leftrightarrow x = 0 \text{ hoặc } x = \frac{9}{5}.$$
- Với $x = 0 \Rightarrow y = 3$ (thỏa mãn $(*)$ và $(**)$).
- Với $x = \dfrac{9}{5} \Rightarrow y = -\dfrac{12}{5}$ (loại vì không thỏa mãn $(**)$).

Vậy hệ phương trình có nghiệm duy nhất $(x; y) = (0; 3)$.

*Phương pháp đồ thị:* Vẽ hai đường cong $x^2 + y^2 = 9$ và $\sqrt{5 - x} + \sqrt{23 + x - 6y} = 2\sqrt{5}$ trên GeoGebra thấy chúng cắt nhau tại điểm duy nhất $(0; 3)$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/526/figures/fig-07-t6.svg' | relative_url }}" alt="Minh họa đồ thị bài T6/522">
  <figcaption>Minh họa hai đường cong cắt nhau tại $(0; 3)$ trong bài T6/522.</figcaption>
</figure>

*Nhận xét (Tạ Duy Phượng):* Có 61 bạn tham gia giải (trong đó 17 bạn THCS). Một số bạn quên điều kiện $g(x) \ge 0$ khi bình phương căn thức nên bị thừa nghiệm. Tòa soạn tuyên dương các bạn giải đúng từ nhiều tỉnh thành trên cả nước.

---

## Bài T7/522

**Đề bài.** Cho các số thực không âm $a, b, c$ thỏa mãn $25a + 45b + 52c \le 95$. Tìm giá trị lớn nhất của biểu thức:
$$P = \frac{a + b}{a + b + 1} + \frac{b + c}{b + c + 1} + \frac{c + a}{c + a + 1}.$$

**Lời giải.**

*Cách 1 (Đánh giá tuyến tính – tác giả đề toán).* Với mọi số thực không âm $a, b, c$, ta chứng minh được:
$$\frac{a + b}{a + b + 1} \le \frac{a + b + 9}{16} \quad (\text{dấu "=" khi } a + b = 3);$$
$$\frac{b + c}{b + c + 1} \le \frac{b + c + 1}{4} \quad (\text{dấu "=" khi } b + c = 1);$$
$$\frac{c + a}{c + a + 1} \le \frac{c + a + 4}{9} \quad (\text{dấu "=" khi } c + a = 2).$$
Cộng ba bất đẳng thức trên theo vế:
$$P \le \frac{25a + 45b + 52c + 181}{144} \le \frac{95 + 181}{144} = \frac{23}{12}.$$
Dấu "=" xảy ra khi $a = 2, b = 1, c = 0$.

*Cách 2 (Bất đẳng thức Cauchy–Schwarz).* Viết lại:
$$P = 3 - \left(\frac{1}{a + b + 1} + \frac{1}{b + c + 1} + \frac{1}{c + a + 1}\right) = 3 - \left(\frac{3^2}{9(a + b + 1)} + \frac{6^2}{36(b + c + 1)} + \frac{4^2}{16(c + a + 1)}\right).$$
Áp dụng bất đẳng thức Schwarz:
$$\frac{3^2}{9(a + b + 1)} + \frac{6^2}{36(b + c + 1)} + \frac{4^2}{16(c + a + 1)} \ge \frac{(3 + 6 + 4)^2}{9(a + b + 1) + 36(b + c + 1) + 16(c + a + 1)}$$
$$= \frac{169}{25a + 45b + 52c + 61} \ge \frac{169}{95 + 61} = \frac{13}{12}.$$
Do đó $P \le 3 - \dfrac{13}{12} = \dfrac{23}{12}$, đạt được khi $a = 2, b = 1, c = 0$. Vậy $\max P = \dfrac{23}{12}$.

*Nhận xét (Trần Hữu Nam):* Cách 2 được đa số các bạn sử dụng rất ngắn gọn. Nhiều bạn từ Bắc Ninh, Hà Nội, Phú Thọ, Hưng Yên, Nghệ An, Hà Tĩnh, Quảng Bình, Thừa Thiên Huế, Đồng Tháp, Bà Rịa – Vũng Tàu, Lâm Đồng, Bình Định, Phú Yên, Đắk Nông có lời giải tốt.

---

## Bài T8/522

**Đề bài.** Cho tam giác $ABC$ có đường tròn nội tiếp $(I)$ tiếp xúc với $BC, CA, AB$ lần lượt tại $D, E, F$. Gọi $M$ là điểm đối xứng của $F$ qua $B$ và $N$ là điểm đối xứng của $E$ qua $C$. Đường cao $DH$ của tam giác $DEF$ cắt $MN$ tại $G$. Chứng minh $DH = DG$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/526/figures/fig-07-t8.svg' | relative_url }}" alt="Hình vẽ bài T8/522">
  <figcaption>Hình vẽ minh họa bài T8/522.</figcaption>
</figure>

**Lời giải.** Do $BF = BD = BM$ nên $\triangle FDM$ vuông tại $D$; tương tự $CE = CD = CN$ nên $\triangle EDN$ vuông tại $D$.

Trên cạnh $EF$ lấy điểm $J$ sao cho $\widehat{EDJ} = \widehat{DNG}$. Khi đó $\widehat{JED} = \widehat{GDN}$ (cùng phụ với $\widehat{EDH}$) nên $\triangle JED \sim \triangle GDN$ (g.g). Suy ra:
$$\frac{JE}{DG} = \frac{DE}{DN} = \cot\widehat{DEC} = \cot\widehat{EFD} \quad (1).$$
Xét hai tam giác $JFD$ và $GDM$ có $\widehat{DGM} = \widehat{DJF}$ (vì $\widehat{DGN} = \widehat{EJD}$) và $\widehat{JFD} = \widehat{GDM}$ (cùng phụ với $\widehat{FDH}$), nên $\triangle JFD \sim \triangle GDM$ (g.g). Suy ra:
$$\frac{JF}{DG} = \frac{DF}{DM} = \cot\widehat{DFB} = \cot\widehat{DEF} \quad (2).$$
Cộng $(1)$ và $(2)$ theo vế:
$$\frac{EF}{DG} = \frac{JE + JF}{DG} = \cot\widehat{EFD} + \cot\widehat{DEF} = \frac{FH}{DH} + \frac{EH}{DH} = \frac{EF}{DH}.$$
Từ đó suy ra $DH = DG$ (đpcm).

*Nhận xét (Hồ Quang Vinh):* Nhiều bạn gửi bài dùng hàng điểm điều hòa và bổ đề ERIQ để giải quyết bài toán. Tòa soạn tuyên dương các bạn học sinh chuyên Toán từ nhiều tỉnh thành có lời giải tốt.

---

## Bài T9/522

**Đề bài.** Cho ba số $x, y, z$ không âm thỏa mãn $x + y + z = 3$. Chứng minh rằng:
$$(x^3 + y^3 + z^3)(x^3y^3 + y^3z^3 + z^3x^3) \le 36(xy + yz + zx).$$

**Lời giải.** Không mất tính tổng quát, giả sử $x \ge y, x \ge z$. Đặt $a = y + z$ (suy ra $x + a = 3$). Ta có:
- $36(xy + yz + zx) \ge 36x(y + z) = 36xa$;
- $x^3 + y^3 + z^3 \le x^3 + (y + z)^3 = x^3 + a^3$;
- $x^3y^3 + y^3z^3 + z^3x^3 \le x^3(y^3 + 3y^2z + 3yz^2 + z^3) = x^3a^3$.

Do đó, đặt $t = xa \ge 0$:
$$36(xy + yz + zx) - (x^3 + y^3 + z^3)(x^3y^3 + y^3z^3 + z^3x^3) \ge 36xa - (x^3 + a^3)x^3a^3$$
$$= xa\left\{36 - \left[(x + a)^3 - 3xa(x + a)\right]x^2a^2\right\} = t\left[36 - (27 - 9t)t^2\right]$$
$$= 9t(t^3 - 3t^2 + 4) = 9t(t - 2)^2(t + 1) \ge 0.$$
Đẳng thức xảy ra khi và chỉ khi $yz = 0$ và $x(3 - x) \in \{0; 2\}$, tức là $(x, y, z)$ là một hoán vị của $(0, 1, 2)$ hoặc của $(0, 0, 3)$.

*Nhận xét (Nguyễn Minh Đức):* Cách đánh giá khéo léo đưa bài toán ba biến về một biến $t = xa$. Đặc biệt, bạn Trần Văn Quân (THPT chuyên Hưng Yên) đã chỉ ra đầy đủ cả 9 bộ dấu bằng, bao gồm các hoán vị của $(0, 0, 3)$.

---

## Bài T10/522

**Đề bài.** Cho dãy số thực $(u_n)$ xác định bởi $u_1 = 16,\ u_2 = 288$ và $u_{n+2} = 18u_{n+1} - 17u_n\ (\forall n \ge 1)$. Tìm số $n$ nhỏ nhất sao cho $u_n$ chia hết cho $2^{2020}$.

**Lời giải.** Bằng quy nạp ta dễ dàng chứng minh công thức tổng quát $u_n = 17^n - 1$. Yêu cầu bài toán là tìm $n$ nhỏ nhất sao cho $2^{2020} \mid (17^n - 1)$.

*Cách 1 (Định lí Euler – Phan Vĩnh Tiến, Phú Yên).* Số $n$ cần tìm là cấp của $17 \pmod{2^{2020}}$. Theo định lí Euler, $17^{\varphi(2^{2020})} \equiv 1 \pmod{2^{2020}}$, do đó $n \mid \varphi(2^{2020}) = 2^{2019}$, suy ra $n = 2^k$ với $k \in \{0, 1, \dots, 2019\}$. Ta có:
$$17^{2^k} - 1 = (17 - 1)(17 + 1)(17^2 + 1)\cdots(17^{2^{k-1}} + 1).$$
Mỗi thừa số $17^{2^i} + 1$ ($i = 0, \dots, k - 1$) chia hết cho $2$ nhưng không chia hết cho $4$, nên $v_2(17^{2^k} - 1) = k + 4$. Để $k + 4 \ge 2020$ ta cần $k \ge 2016$, nên $n_{\min} = 2^{2016}$.

*Cách 2 (Bổ đề LTE – Trần Văn Quân, Hưng Yên; Nguyễn Quang Huy, Huế).* Với hai số lẻ $x, y$ thỏa mãn $4 \mid (x - y)$, ta có $v_2(x^n - y^n) = v_2(x - y) + v_2(n)$. Áp dụng cho $x = 17, y = 1$:
$$v_2(17^n - 1) = v_2(16) + v_2(n) = 4 + v_2(n) \ge 2020 \Leftrightarrow v_2(n) \ge 2016.$$
Vậy giá trị nhỏ nhất của $n$ là $2^{2016}$.

*Nhận xét (Đặng Hùng Thắng):* Khi áp dụng bổ đề LTE trong bài thi, các bạn cần chứng minh lại bổ đề.

---

## Bài T11/522

**Đề bài.** Tìm tất cả các hàm số $f: \mathbb{Z}^+ \to \mathbb{Z}^+$ thỏa mãn:
$$f\left(\frac{f(n)}{n^{2020}}\right) = n^{2021} \quad (1), \quad \forall n \in \mathbb{Z}^+.$$

**Lời giải.** Từ $(1)$ suy ra $\dfrac{f(n)}{n^{2020}} \in \mathbb{Z}^+,\ \forall n \in \mathbb{Z}^+\ (2)$.
Thay $n = 1$ vào $(1)$ và kết hợp $(2)$: $f(f(1)) = 1$ và $f(f(1)) \mathrel{\vdots} f(1)^{2020}$, suy ra $f(1) = 1$.

Ta chứng minh $f(n) = n^{2021}\ (\forall n \in \mathbb{Z}^+)$ bằng quy nạp. Với $n = 1$ đúng. Giả sử $f(m) = m^{2021}$ với mọi $1 \le m \le k$. Thay $n = k + 1$ vào $(1)$:
$$f\left(\frac{f(k+1)}{(k+1)^{2020}}\right) = (k + 1)^{2021} \quad (4).$$
Đặt $a = \dfrac{f(k+1)}{(k+1)^{2020}} \in \mathbb{Z}^+$, thì $f(a) = (k + 1)^{2021}$. Thay $n = a$ vào $(1)$ được $f\left(\dfrac{f(a)}{a^{2020}}\right) = a^{2021}$.
- Nếu $a < k + 1$: theo giả thiết quy nạp $f(a) = a^{2021}$, kết hợp $f(a) = (k + 1)^{2021}$ suy ra $a = k + 1$, mâu thuẫn.
- Nếu $a > k + 1$: khi đó $\dfrac{(k + 1)^{2021}}{a^{2020}} < k + 1$, nên theo giả thiết quy nạp:
  $$a^{2021} = f\left(\frac{(k + 1)^{2021}}{a^{2020}}\right) = \left(\frac{(k + 1)^{2021}}{a^{2020}}\right)^{2021} \Rightarrow a = k + 1, \quad \text{mâu thuẫn}.$$

Do đó $a = k + 1$, tức là $f(k + 1) = (k + 1)^{2021}$. Thử lại thỏa mãn. Vậy $f(n) = n^{2021}\ (\forall n \in \mathbb{Z}^+)$.

*Nhận xét (Nguyễn Văn Mậu):* Dạng phương trình hàm số học cơ bản; ngoài quy nạp, một số bạn dùng nguyên lí kẹp cũng rất gọn.

---

## Bài T12/522

**Đề bài.** Cho tam giác $ABC$, $A'$ là điểm đối xứng của $A$ qua trung điểm $M$ của $BC$. $AA'$ cắt đường tròn $(A'BC)$ tại điểm thứ hai $K$. Gọi $I, J$ lần lượt là tâm các đường tròn $(KAB)$ và $(KAC)$. $IJ$ cắt $BC$ tại $S$. Chứng minh rằng $SA$ là tiếp tuyến của đường tròn $(O)$ ngoại tiếp tam giác $ABC$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/526/figures/fig-07-t12.svg' | relative_url }}" alt="Hình vẽ bài T12/522">
  <figcaption>Hình vẽ minh họa bài T12/522.</figcaption>
</figure>

**Lời giải.** Dễ thấy:
$$MB^2 = MC^2 = -\overline{MB}\cdot\overline{MC} = -\overline{MA'}\cdot\overline{MK} = \overline{MA}\cdot\overline{MK}.$$
Do đó $BC$ là tiếp tuyến chung của hai đường tròn $(I) = (KAB)$ và $(J) = (KAC)$. Suy ra $S = IJ \cap BC$ là tâm phép vị tự ngoài biến $(I)$ thành $(J)$, đồng thời là tâm phép nghịch đảo ngoài biến $(I)$ thành $(J)$. Vì $B \in (I)$ và $C \in (J)$ là cặp điểm tương ứng qua phép nghịch đảo này, còn $A \in (I) \cap (J)$ là điểm bất động, nên:
$$SA^2 = \overline{SB}\cdot\overline{SC}.$$
Điều đó chứng tỏ $SA$ là tiếp tuyến của đường tròn $(O) = (ABC)$ (đpcm).

*Nhận xét (Nguyễn Minh Hà):* Một số bạn giải gọn bằng nhận xét $\dfrac{KB}{KC} = \dfrac{AB}{AC}$ và chứng minh $S$ là tâm đường tròn Apollonius ứng với đỉnh $A$ của $\triangle ABC$.

---

## Bài L1/522 *(bản in ghi nhầm L1/520)*

**Đề bài.** Sóng cơ truyền từ một nguồn điểm trên mặt nước với bước sóng $12\text{ cm}$ và tốc độ $6\text{ m/s}$. Hai điểm $A, B$ cùng nằm trên một phương truyền sóng cách nhau $2\text{ cm}$. Tại thời điểm $t$, khi li độ dao động tại $A$ là $u_A = +2\text{ mm}$ thì li độ dao động tại $B$ là $u_B = -2\text{ mm}$. Biết sóng truyền từ $B$ đến $A$. Điểm $A$ có li độ $2\sqrt{3}\text{ mm}$ *(bản in ghi nhầm cm)* sau thời gian ngắn nhất kể từ thời điểm $t$ là bao nhiêu?

**Lời giải.** Gọi $C$ là trung điểm của $AB$. Do $AC = 1\text{ cm} = \dfrac{\lambda}{12}$ nên tại thời điểm $t$, $C$ ở vị trí cân bằng, còn $A$ có li độ $u_A = \dfrac{a}{2}$ (với biên độ $a = 4\text{ mm}$) và đang chuyển động ngược chiều dương. Thời gian ngắn nhất để $A$ đi từ vị trí hiện tại về vị trí cân bằng, xuống biên âm, quay lại vị trí cân bằng rồi lên li độ $a\dfrac{\sqrt{3}}{2}$ là:
$$\Delta t = \frac{T}{12} + \frac{T}{2} + \frac{T}{6} = \frac{3T}{4} = \frac{3\lambda}{4v} = \frac{3 \cdot 0{,}12}{4 \cdot 6} = 0{,}015\text{ s}.$$

*Nhận xét (Nguyễn Xuân Quang):* Chỉ có bạn Nguyễn Ái Huyền Trang (12 Toán 2, THPT chuyên Quốc học Huế) có lời giải đúng.

---

## Bài L2/522

**Đề bài.** Một khu tập thể tiêu thụ công suất điện $14289\text{ W}$ ở điện áp hiệu dụng $U = 220\text{ V}$. Điện trở dây tải điện là $r$. Khi không dùng máy hạ áp, để các dụng cụ hoạt động bình thường thì điện áp hiệu dụng nơi cung cấp là $U_1 = 359\text{ V}$, và điện áp tức thời ở hai đầu khu tập thể sớm pha $\dfrac{\pi}{6}$ so với dòng điện. Khi dùng máy hạ áp lí tưởng tỉ số $\dfrac{N_1}{N_2} = 15$ (hệ số công suất mạch sơ cấp bằng $1$), điện áp hiệu dụng nơi cung cấp cần bằng bao nhiêu để các dụng cụ vẫn hoạt động bình thường?

**Lời giải.** Khi không dùng máy biến áp, cường độ dòng điện trên đường dây tải:
$$I = \frac{\mathcal{P}}{U\cos\varphi} = \frac{14289}{220\cos\dfrac{\pi}{6}} = 75\text{ A}.$$
Độ giảm điện áp trên đường dây $\Delta U_1 = U_1 - U = Ir \Rightarrow r = \dfrac{359 - 220}{75} = \dfrac{139}{75}\,\Omega$.

Khi dùng máy biến áp, điện áp hai đầu cuộn sơ cấp là $U' = U\dfrac{N_1}{N_2} = 15 \cdot 220 = 3300\text{ V}$. Cường độ dòng điện chạy qua cuộn sơ cấp:
$$I' = I\frac{N_2}{N_1} = \frac{75}{15} = 5\text{ A}.$$
Độ giảm điện áp trên đường dây lúc này là $\Delta U_2 = I'r = 5 \cdot \dfrac{139}{75} \approx 9{,}27\text{ V}$. Vậy điện áp hiệu dụng tại nơi cung cấp là:
$$U_2 = U' + \Delta U_2 \approx 3309\text{ V}.$$

*Nhận xét (Đinh Thị Thái Quỳnh):* Chúc mừng các bạn từ Đồng Tháp và Thừa Thiên Huế đã có lời giải đúng.
