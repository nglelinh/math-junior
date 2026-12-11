---
layout: thtt_article
title: "Giải bài kì trước (Các bài T1/236 – T10/236 và L1/236 – L2/236)"
slug: "02-giai-bai-ky-truoc-236"
section: "Giải bài kì trước"
author: "Đặng Viễn, Lê Thống Nhất, Tô Nguyên, Vũ Kim Thủy, Nguyễn Khắc Minh, Nguyễn Văn Mậu, Nguyễn Đăng Phát, Mai Anh"
issue: 240
month: "06"
year: 1997
magazine_pages: "3–10"
pages: "3–10"
lang: vi
permalink: /thtt/240/02-giai-bai-ky-truoc-236/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/240/photos/giai-bai-ky-truoc.webp' | relative_url }}" alt="Giải bài kì trước — THTT Số 240">
</figure>

## Bài T1/236

**Đề bài.** Tìm ước số chung lớn nhất của $2^{1964} - 1$ và $2^{1996} - 1$.

**Lời giải** *(Dựa theo Đoàn Hải Giang, 7A Năng Khiếu Quỳnh Lưu, Nghệ An).* Trước hết, ta xét bài toán sau đây:

> "Với $a, m, n \in \mathbb{N}^+$ thì $a^{mn} - 1$ chia hết cho $a^m - 1$; $a^n - 1$" $(*)$ (vì phép chia đa thức $a^{mn} - 1$ cho các đa thức $a^m - 1$; $a^n - 1$ là không có dư).

Bây giờ ta phát biểu và chứng minh bài toán tổng quát sau đây:

> "Với $a, m, n \in \mathbb{N}$ và $a > 1$ thì $(a^m - 1; a^n - 1) = a^{(m; n)} - 1$."

Thật vậy, đặt $d_1 = (a^m - 1; a^n - 1)$ và $d_2 = (m; n)$, ta phải chứng minh $d_1 = a^{d_2} - 1$. Từ $(*)$, ta có $a^{d_2} - 1$ là ước của $a^m - 1$; $a^n - 1$, suy ra $a^{d_2} - 1$ là ước của $d_1$ $(**)$.

Đảo lại, do $d_2 > 0$ và là ước số của $m, n$ nên dễ dàng tìm được hai số nguyên dương $x, y$ thỏa mãn $mx - ny = d_2$. Mặt khác, do $d_1$ là ước của $a^m - 1$; $a^n - 1$ nên từ $(*)$, ta có $d_1$ là ước của $a^{mx} - 1$; $a^{ny} - 1$. Do đó $d_1$ là ước của:
$$(a^{mx} - 1) - (a^{ny} - 1) = a^{mx} - a^{ny} = a^{ny}(a^{mx - ny} - 1) = a^{ny}(a^{d_2} - 1).$$

Mà $(d_1; a) = 1$ nên $d_1$ là ước của $a^{d_2} - 1$ $(***)$. Kết hợp $(***)$ với $(**)$, ta có $d_1 = a^{d_2} - 1$. Và bài toán tổng quát đã được giải xong.

Áp dụng vào bài toán đang giải, ta có số cần tìm là $2^4 - 1 = 15$, vì $(1964; 1996) = 4$.

**Nhận xét.** Có 175 bài giải, tất cả đều giải đúng, trong đó có một số bạn cũng dùng lời giải tổng quát như trên. Ngoài bạn Đoàn Hải Giang ra, còn có nhiều bạn ở Thanh Hóa, Hà Nội, Vĩnh Phúc, Phú Thọ, Hải Phòng, Nam Định, Bạc Liêu có lời giải tốt (như Lê Kim Phượng, Lê Trọng Sơn, Nguyễn Thành Trung, Trần Lưu Vân, Trần Minh Quân, Kiều Việt Cường, Nguyễn Kim Sở, Lê Minh Anh, Phùng Văn Huân, Lương Thế Nhân).

*ĐẶNG VIỄN*

## Bài T2/236

**Đề bài.** Giải hệ phương trình:
$$\begin{cases} x^4 + y^4 + z^4 = 8(x + y + z) & (1) \\ xyz = 8 & (2) \end{cases}$$

**Lời giải** *(của nhiều bạn).* Ta có:
$$(a - b)^2 + (b - c)^2 + (c - a)^2 \ge 0 \quad \forall a, b, c \implies a^2 + b^2 + c^2 \ge ab + bc + ca \quad \forall a, b, c.$$

Bất đẳng thức trở thành đẳng thức $\iff a = b = c$. Áp dụng vào bài toán này ta có:
$$x^4 + y^4 + z^4 \ge x^2y^2 + y^2z^2 + z^2x^2 \ge (xy)(yz) + (yz)(zx) + (zx)(xy) = xyz(x + y + z).$$

Kết hợp với $(2)$ thì $x^4 + y^4 + z^4 \ge 8(x + y + z)$. Theo $(1)$ thì bất đẳng thức trở thành đẳng thức. Do đó hệ đã cho tương đương với:
$$\begin{cases} x^2 = y^2 = z^2 \\ xy = yz = zx \\ xyz = 8 \end{cases} \iff x = y = z = 2.$$

**Nhận xét.**
1. Trong 267 bài giải gửi về có hai bạn giải sai tìm ra 4 nghiệm và một số bạn lí luận sai: "$x^4 + y^4 + z^4 \ge 3\sqrt[3]{x^4y^4z^4} = 48 \Rightarrow 8(x + y + z) \ge 48 \Rightarrow x + y + z \ge 6$. Dấu đẳng thức xảy ra (tại sao lại xảy ra?) $\iff x = y = z = 2$".
2. Nhiều bạn sử dụng bất đẳng thức theo những hướng khác phức tạp hơn (tuy vẫn đúng!).
3. Hai bạn Phan Việt Bắc (9T Phan Bội Châu, Nghệ An) và Lại Thành Nam (8A Chuyên Quỳnh Phụ, Thái Bình) có nhận xét đúng: "thay $8$ bởi $a \ne 0$ thì hệ vẫn có nghiệm duy nhất $x = y = z = \sqrt[3]{a}$" (yêu cầu $a \ne 0$ để đỡ tầm thường).
4. Các bạn có lời giải tốt hơn đại diện từ nhiều tỉnh thành: Thanh Hóa (Lê Trọng Sơn, Mai Văn Hà), Nam Định (Nguyễn Trung Quân, Nguyễn Tiến Dũng), Quảng Ngãi (Nguyễn Tiến Khải, Hà Quang Đạt, Nguyễn Thị Phương Uyên), Đà Nẵng (Hoàng Thế Long), Hà Tĩnh (Phan Công Đức), Đắc Lắc, Nghệ An, Hà Nội, Thừa Thiên – Huế, TP Hồ Chí Minh, Bắc Ninh, Khánh Hòa, Phú Thọ, Hà Tây, Bạc Liêu, Hải Dương, Thái Bình, Cà Mau, Quảng Ninh, Vĩnh Phú, Ninh Bình, Hà Nam, An Giang.

*LÊ THỐNG NHẤT*

## Bài T3/236

**Đề bài.** Cho $2n$ số $a_1, a_2, \dots, a_n$; $b_1, b_2, \dots, b_n$ thỏa mãn:
1. $a_1 \le a_2 \le \dots \le a_n$ (và điều kiện $a_1 \ge 0$),
2. $b_i \ge 0\ \forall i = \overline{1, n}$.

Đặt $m = \min\limits_{1 \le i < j \le n} (a_j - a_i, a_1)$, $M = \max\limits_{1 \le i \le n} \{b_i\}$. Chứng minh rằng:
$$M(a_1b_1 + a_2b_2 + \dots + a_nb_n) \ge \frac{m}{2}(b_1 + b_2 + \dots + b_n)^2.$$

**Lời giải** *(của Phan Thanh Tùng, 9TA, Phan Bội Châu, Nghệ An).* Điều kiện: $a_1 \ge 0$. Vì nếu $a_1 < 0$ thì khi cho $a_2 = a_3 = \dots = a_n = 0$; $b_1 = 1, b_2 = b_3 = \dots = b_n = 0$, ta có:
$$M(a_1b_1 + a_2b_2 + \dots + a_nb_n) \ge \frac{m}{2}(b_1 + b_2 + \dots + b_n)^2 \quad \text{trở thành} \quad a_1 \ge \frac{a_1}{2}$$
(vô lí vì $a_1 < 0$).

Với $a_1 \ge 0$ ta suy ra $m \ge 0$. Ta lại có $a_1 \ge m$; $a_2 - a_1 \ge m \Rightarrow a_2 \ge 2m$ và từ đó suy ra $a_3 \ge 3m, \dots, a_n \ge n \cdot m$. Vậy có:
$$\begin{aligned}
M(a_1b_1 + a_2b_2 + \dots + a_nb_n) &\ge M(mb_1 + 2mb_2 + \dots + nmb_n) \\
&= mM(b_1 + 2b_2 + \dots + nb_n) \\
&= m\big[M(b_1 + b_2 + \dots + b_n) + M(b_2 + b_3 + \dots + b_n) + \dots + M(b_{n-1} + b_n) + Mb_n\big] \\
&\ge m\big[b_1(b_1 + b_2 + \dots + b_n) + b_2(b_2 + b_3 + \dots + b_n) + \dots + b_{n-1}(b_{n-1} + b_n) + b_n^2\big] \\
&= \frac{m}{2}\big[(b_1^2 + b_2^2 + \dots + b_n^2) + (b_1 + b_2 + \dots + b_n)^2\big] \\
&\ge \frac{m}{2}(b_1 + b_2 + \dots + b_n)^2 \quad \text{(đpcm)}.
\end{aligned}$$

Dấu "$=$" xảy ra khi $b_1 = b_2 = \dots = b_n = 0$ hoặc khi $a_1 = a_2 = \dots = a_n = 0$.

**Nhận xét.**
1. Đề tiếng Việt của bài này in thiếu (điều kiện $a_1 \ge 0$). Thành thật xin lỗi bạn đọc và tác giả đề ra.
2. Các bạn có lời giải tốt: Hà Quang Chiến (Phú Thọ), Đỗ Thu Hà (Hòa Bình), Lưu Tiến Đức (Hà Tây), Phan Việt Bắc (Nghệ An), Trần Tuấn Anh (Khánh Hòa).

*TÔ NGUYÊN*

## Bài T4/236

**Đề bài.** Cho tam giác $ABC$ với điểm $D$ ở bên trong sao cho $AB = AC$; $\widehat{BAC} = 80^\circ$; $\widehat{DBC} = 20^\circ$; $\widehat{DCB} = 40^\circ$. Gọi $F$ là giao điểm của đường vuông góc với $AC$ kẻ qua $D$ và $E$ là điểm đối xứng với $F$ qua $BD$. Tam giác $ADE$ là tam giác gì, tại sao?

*(Chú thích: $F$ là giao điểm của đường vuông góc với $AC$ kẻ qua $D$ với cạnh $BC$.)*

**Lời giải** *(Dựa theo Lê Anh Vinh, 8A1 THCS Giảng Võ, Hà Nội).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/240/figures/fig-02-t4-236.svg' | relative_url }}" alt="Hình vẽ giải bài T4/236 — Tam giác cân ABC với M, N, D, E, F, H">
  <figcaption>Hình bài T4/236</figcaption>
</figure>

Lấy các điểm $M$ và $N$ ở bên trong $\triangle ABC$ sao cho các tam giác $MAB$, $NAC$ cân đỉnh $M, N$ với các góc đáy đều bằng $10^\circ$. Suy ra $\triangle MAB = \triangle NAC$ (g.c.g.), và ta có $BM = MA = AN = NC$. Hơn nữa, $\widehat{MAN} = 80^\circ - 10^\circ - 10^\circ = 60^\circ$ nên $\triangle AMN$ đều, và ta có $MN = MA = MB$.

Kẻ phân giác $Ax$ của góc $BAC$, ta có $Ax$ cũng là phân giác góc $MAN$ (vì $\widehat{BAM} = 10^\circ = \widehat{CAN}$). Mà các tam giác $ABC$, $AMN$ cân đỉnh $A$ nên các đáy $BC, MN$ cùng vuông góc với $Ax$ và song song với nhau.

Do $MN = MB$ nên $\triangle MBN$ cân đỉnh $M$ và ta có $\widehat{MBN} = \widehat{MNB}$. Hơn nữa, $\widehat{MNB} = \widehat{NBC}$ (so le trong) nên:
$$\widehat{NBM} = \widehat{NBC} = \frac{\widehat{ABC} - \widehat{ABM}}{2} = \frac{50^\circ - 10^\circ}{2} = 20^\circ.$$

Suy ra tia $BN$ trùng với tia $BD$ $(1)$. Ta lại có $\widehat{BCN} = \widehat{BCA} - \widehat{NCA} = 50^\circ - 10^\circ = 40^\circ$ nên tia $CN$ trùng với tia $CD$ $(2)$. Kết hợp $(2)$ với $(1)$, ta có $N$ trùng với $D$ $(3)$.

Kéo dài $BM$ cho tới cắt $AC$ tại $H$, ta có $\widehat{AHB} = 180^\circ - \widehat{MBA} - \widehat{BAH} = 180^\circ - 10^\circ - 80^\circ = 90^\circ$, suy ra $BM \parallel DF$ (vì cùng vuông góc với $AC$), và kết hợp với $MN \parallel BF$, ta có $BMDF$ là hình bình hành. Mà $BM = MN = MD$ nên $BMDF$ là hình thoi, suy ra $M$ đối xứng với $F$ qua $BD$ và trùng với $E$. Kết hợp với $(3)$ ta có $\triangle ADE$ trùng với $\triangle AMN$ và là tam giác đều.

**Nhận xét.** Có 60 bài giải trong đó có 1 bài trả lời là tam giác thường, 3 bài trả lời là tam giác cân, còn lại đều trả lời đúng. Lời giải tốt gồm các bạn từ Hà Nội, Nam Định, TP Hồ Chí Minh, Bắc Ninh, Nghệ An, Vĩnh Phúc, Hà Tây, Khánh Hòa (như Lê Anh Vinh, Chu Thế Sơn, Vũ Tiết Tài, Trần Đức Hiếu, Chung Nhân Phú, Hoàng Tùng, Phan Thanh Trung, Hồ Nghĩa Chất, Vũ Văn Phong, Nguyễn Trung Lập, Phan Lạc Linh, Trần Tuấn Anh).

*ĐẶNG VIỄN*

## Bài T5/236

**Đề bài.** Cho $\triangle ABC$. Kẻ $AD$ và $AE$ là hai phân giác trong và ngoài tại đỉnh $A$. Đường tròn ngoại tiếp $\triangle ABC$ có bán kính bằng $1$. Biết rằng $AD = AE$. Tính $AD$ khi $\triangle ABC$ có diện tích lớn nhất.

**Lời giải.** Dễ dàng chứng minh $\triangle ADE$ vuông cân tại $A \Rightarrow \widehat{ADE} = 45^\circ$. Kẻ $AH \perp DE$ $(1)$. Ta có $AD = AH\sqrt{2}$ $(*)$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/240/figures/fig-02-t5-236.svg' | relative_url }}" alt="Hình vẽ giải bài T5/236 — Đường tròn ngoại tiếp (O), phân giác AD, AE">
  <figcaption>Hình bài T5/236</figcaption>
</figure>

Gọi $F$ là giao của $AD$ với $(O)$. Ta có $\text{sđ}\,\overparen{BF} = \text{sđ}\,\overparen{CF}$ và $OF \perp BC$ tại $I$ $(2)$.

Mặt khác:
$$\text{sđ}\,\widehat{ADB} = \frac{1}{2}\big(\text{sđ}\,\overparen{AB} + \text{sđ}\,\overparen{FC}\big) = \frac{1}{2}\big(\text{sđ}\,\overparen{AB} + \text{sđ}\,\overparen{BF}\big) = \frac{1}{2}\text{sđ}\,\overparen{AF}.$$

Suy ra $\text{sđ}\,\overparen{AF} = 90^\circ$. Vậy $\widehat{AOF} = 90^\circ$ $(3)$.

Từ $(1), (2), (3)$ ta có $AOIH$ là hình chữ nhật. Từ đó $AH = OI$ $(**)$. Ta có:
$$S_{\triangle ABC} = \frac{AH \cdot BC}{2} = OI \cdot CI = \sqrt{R^2 - CI^2} \cdot IC = \sqrt{(1 - IC^2)IC^2}.$$

Mà $(1 - IC^2) + IC^2 = 1$ không đổi nên $S_{\triangle ABC}$ đạt giá trị lớn nhất khi và chỉ khi:
$$1 - IC^2 = IC^2 \iff IC = \frac{1}{\sqrt{2}} \implies BC = \sqrt{2} = \sqrt{1 + 1} \iff \triangle OBC \text{ vuông cân tại } O \iff OI = \frac{1}{2}BC = \frac{1}{\sqrt{2}} \quad (***).$$

Từ $(*), (**)$ và $(***)$ ta có $AD = 1$ khi $\triangle ABC$ có diện tích lớn nhất.

**Nhận xét.** Nhiều bạn giải không đúng bài này. Các bạn có lời giải tốt đại diện từ Thái Nguyên, Phú Thọ, Vĩnh Phúc, Bắc Ninh, Hà Tây, Hải Phòng, Hà Nội, Thái Bình, Nam Định, Thanh Hóa, Nghệ An, Hà Tĩnh, Quảng Nam, Khánh Hòa, TP HCM, Trà Vinh, An Giang.

*VŨ KIM THỦY*

## Bài T6/236

**Đề bài.** Cho dãy $\{a_n\}$ thỏa mãn:
$$a_1 = a;\qquad a_{n+1} = \frac{2a_n^3 - 2a_n^2 - 2}{3a_n^2 - 4a_n - 1} \quad \text{với mọi } n \in \mathbb{Z}^+.$$
Chứng minh rằng, nếu $|a| \ge 2$ thì dãy $\{a_n\}$ hội tụ. Tính giới hạn của dãy trong trường hợp đó.

**Lời giải.** Ta có:
$$a_{n+1} - a_n = \frac{2a_n^3 - 2a_n^2 - 2}{3a_n^2 - 4a_n - 1} - a_n = \frac{(1 - a_n^2)(a_n - 2)}{3a_n^2 - 4a_n - 1} \quad \forall n \in \mathbb{N}^*,$$
$$a_{n+1} - 2 = \frac{2a_n^3 - 2a_n^2 - 2}{3a_n^2 - 4a_n - 1} - 2 = \frac{2a_n(a_n - 2)^2}{3a_n^2 - 4a_n - 1} \quad \forall n \in \mathbb{N}^*,$$
$$a_{n+1} + 1 = \frac{2a_n^3 - 2a_n^2 - 2}{3a_n^2 - 4a_n - 1} + 1 = \frac{(a_n + 1)^2(2a_n - 3)}{3a_n^2 - 4a_n - 1} \quad \forall n \in \mathbb{N}^*.$$

Dựa vào các đẳng thức trên, với lưu ý rằng $3a_n^2 - 4a_n - 1 = (a_n - 2)^2 + 2\left(a_n^2 - \dfrac{3}{2}\right)$, bằng phương pháp quy nạp theo $n$ dễ dàng chứng minh được rằng:
- Nếu $a_1 = a \ge 2$ thì $a_n \ge 2\ \forall n \in \mathbb{N}^*$ và $a_{n+1} \le a_n\ \forall n \in \mathbb{N}^*$.
- Nếu $a_1 = a \le -2$ thì $a_n < -1\ \forall n \ge 2$ và $a_{n+1} \ge a_n\ \forall n \in \mathbb{N}^*$.

Từ đó:
- Nếu $a \ge 2$ thì dãy $\{a_n\}$ là dãy không tăng và bị chặn dưới bởi $2$ $(1)$.
- Nếu $a \le -2$ thì dãy $\{a_n\}$ là dãy không giảm và bị chặn trên bởi $-1$ $(2)$.

Suy ra với $|a| \ge 2$ thì dãy $\{a_n\}$ là dãy hội tụ. Đặt $\alpha = \lim\limits_{n \to \infty} a_n$. Từ công thức xác định dãy $\{a_n\}$ và $(1), (2)$ ta có:
$$\alpha = \frac{2\alpha^3 - 2\alpha^2 - 2}{3\alpha^2 - 4\alpha - 1}, \qquad \alpha \ge 2 \text{ nếu } a \ge 2,\quad \alpha \le -1 \text{ nếu } a \le -2.$$

Từ đó suy ra:
- Nếu $a \ge 2$ thì $\lim\limits_{n \to \infty} a_n = 2$.
- Nếu $a \le -2$ thì $\lim\limits_{n \to \infty} a_n = -1$.

**Nhận xét.**
1. Do sơ suất nên công thức xác định dãy $\{a_n\}$ trong đề bài đã bị in nhầm. Tuy nhiên hầu hết các bạn gửi lời giải tới Tòa soạn đã giải bài toán được in đúng ở phần đề bài bằng tiếng Anh. Các bạn giải đúng bài toán đã được in ở phần đề bài bằng tiếng Việt vẫn được điểm tối đa của bài toán.
2. Các bạn có lời giải hoàn chỉnh: Lê Thế Tân (Đắc Lắc), Trần Huỳnh Thế Khanh (Trà Vinh), Nguyễn Xuân Hà (Quảng Ngãi), Đinh Trung Hoàng (Thừa Thiên – Huế), Trần Đức Thuận (Quảng Bình), Ngô Anh Tuấn, Nguyễn Trung Thành, Hồ Sỹ Ngọc, Trần Nam Dũng, Đặng Đức Hạnh, Nguyễn Thịnh (Nghệ An), Hoàng Trung Tuyến, Lê Duy Diễn (Thanh Hóa), Nguyễn Đức Mạnh, Văn Sỹ Thủy (Hà Nội), Nguyễn Tiến Mạnh (Bắc Giang), Phạm Hải Trung (ĐHQG Hà Nội).
3. Nhiều bạn cho lời giải sai do đã vội vàng làm phép tương tự khi xét dãy $\{a_n\}$ trong trường hợp $a \le -2$.

*NGUYỄN KHẮC MINH*

## Bài T7/236

**Đề bài.**
a) Giải phương trình $\cos 3x = \dfrac{1}{2}$.
b) Áp dụng kết quả của câu trên để tính các tổng sau đây:
$$S_1 = \cos\frac{\pi}{9} + \cos\frac{7\pi}{9} + \cos\frac{13\pi}{9},$$
$$S_2 = \cos\frac{\pi}{9}\cos\frac{7\pi}{9} + \cos\frac{7\pi}{9}\cos\frac{13\pi}{9} + \cos\frac{13\pi}{9}\cos\frac{\pi}{9},$$
$$S_3 = \cos\frac{\pi}{9}\cos\frac{7\pi}{9}\cos\frac{13\pi}{9}.$$

**Lời giải** *(của đa số các bạn).*
a) Viết phương trình dưới dạng $\cos 3x = \cos\dfrac{\pi}{3}$ $(*)$. Từ đó, ta được:
$$x = \pm\frac{\pi}{9} + \frac{2k\pi}{3};\qquad k \in \mathbb{Z}.$$

b) Sử dụng hệ thức $\cos 3t = 4\cos^3 t - 3\cos t$, viết phương trình $(*)$ dưới dạng:
$$4\cos^3 x - 3\cos x = \cos\frac{\pi}{3} \iff \cos^3 x - \frac{3}{4}\cos x - \frac{1}{8} = 0.$$

Từ đó, theo a) ta được phương trình bậc 3 theo $\cos x$ có các nghiệm:
$$\cos\frac{\pi}{9};\qquad \cos\left(\frac{\pi}{9} + \frac{2\pi}{3}\right) = \cos\frac{7\pi}{9};\qquad \cos\left(\frac{\pi}{9} + \frac{4\pi}{3}\right) = \cos\frac{13\pi}{9}.$$

Vậy $(*) \iff \left(\cos x - \cos\dfrac{\pi}{9}\right)\left(\cos x - \cos\dfrac{7\pi}{9}\right)\left(\cos x - \cos\dfrac{13\pi}{9}\right) = 0 \iff \cos^3 x - S_1 \cos^2 x + S_2 \cos x - S_3 = 0$.

Hay:
$$S_1 = 0;\qquad S_2 = -\frac{3}{4};\qquad S_3 = \frac{1}{8}.$$

**Nhận xét.** Tòa soạn nhận được rất nhiều lời giải của các bạn từ hơn 30 tỉnh thành trên cả nước, đa số các lời giải gửi đến đều đúng. Một số bạn còn cho cách tổng quát hóa bài toán bằng cách thay $\dfrac{1}{2}$ bởi $\cos\alpha$ ($\alpha$ tùy ý).

*NGUYỄN VĂN MẬU*

## Bài T8/236

**Đề bài.** Cho $a > 0$ và $f$ là hàm số liên tục trên $[a, +\infty)$. Giả sử rằng:
$$\int_a^t f^2(x)\,dx \le \int_a^t x^2\,dx \quad \text{với mọi } t \ge a. \tag{1}$$
Chứng tỏ rằng:
$$\int_a^b f(x)\,dx \le \int_a^b x\,dx \quad \text{với mọi } b \ge a.$$

**Lời giải.** Với $t$ bất kì $> a$ ta có:
$$\int_a^t (mx - f(x))^2\,dx = m^2 \int_a^t x^2\,dx - 2m \int_a^t x f(x)\,dx + \int_a^t f^2(x)\,dx \ge 0 \quad \forall m \in \mathbb{R}.$$

Do $\int_a^t x^2\,dx > 0\ \forall t > a$ nên, khi coi vế trái của bất đẳng thức trên là tam thức bậc hai đối với $m$, ta được:
$$\left(\int_a^t x f(x)\,dx\right)^2 \le \int_a^t x^2\,dx \cdot \int_a^t f^2(x)\,dx \quad \forall t > a.$$

Kết hợp với $(1)$ suy ra:
$$\left(\int_a^t x f(x)\,dx\right)^2 \le \left(\int_a^t x^2\,dx\right)^2 \quad \forall t > a.$$

Dẫn tới:
$$\int_a^t x f(x)\,dx \le \int_a^t x^2\,dx \quad \forall t > a,$$
hay $\int_a^t x[x - f(x)]\,dx \ge 0\ \forall t > a$.

Với mỗi $t > a$, đặt $F(t) = \int_a^t x[x - f(x)]\,dx$. Ta có $F(t) \ge 0\ \forall t > a$ và $F'(t) = t[t - f(t)]$. Do đó, với $b > a$ ta có:
$$\int_a^b (x - f(x))\,dx = \int_a^b \frac{1}{x}[x(x - f(x))]\,dx = \left.\frac{1}{x}F(x)\right|_a^b + \int_a^b \frac{1}{x^2}F(x)\,dx = \frac{F(b)}{b} + \int_a^b \frac{F(x)}{x^2}\,dx \ge 0.$$

Với $b = a$ thì $\int_a^b (x - f(x))\,dx = 0$. Vậy $\int_a^b (x - f(x))\,dx \ge 0\ \forall b \ge a$, hay:
$$\int_a^b f(x)\,dx \le \int_a^b x\,dx \quad \forall b \ge a.$$

**Nhận xét.**
1. Có rất ít bạn gửi lời giải cho bài toán và hầu hết các bạn cho lời giải sai vì đã mắc phải những sai lầm, chẳng hạn cho rằng "từ $\int_a^b f(x)\,dx \le \int_a^b g(x)\,dx$ suy ra $f(x) \le g(x)\ \forall x \in [a, b]$" (?!), hay "$\int_a^b 1\,dx = 1\ \forall b \ge a$" (?!), hoặc "nếu $f(x) \ge 0\ \forall x \in [a, b]$ thì $\left(\int_a^b f(x)\,dx\right)^{1/2} = \int_a^b \sqrt{f(x)}\,dx$" (?!), v.v...
2. Có duy nhất bạn Nguyễn Đức Mạnh (11A PTTH Cổ Loa – Đông Anh – Hà Nội) giải đúng bài toán, tuy nhiên cách giải của bạn hơi dài.

*NGUYỄN KHẮC MINH*

## Bài T9/236

**Đề bài.** Cho tam giác $ABC$ nội tiếp đường tròn $(O)$. Gọi $(O_1, R_1)$, $(O_2, R_2)$, $(O_3, R_3)$ lần lượt là tâm và bán kính các đường tròn tiếp xúc ngoài với $(O)$, đồng thời tiếp xúc với các cặp tia $AB, AC$; $BC, BA$; $CA, CB$ và $r$ là bán kính đường tròn nội tiếp tam giác. Chứng minh rằng:
$$R_1 + R_2 + R_3 \ge 12r.$$

**Lời giải 1** *(Dựa theo Nguyễn Thịnh và Trần Nam Dũng, 11CT, PTTH Phan Bội Châu, Nghệ An).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/240/figures/fig-02-t9-236.svg' | relative_url }}" alt="Hình vẽ giải bài T9/236 — Đường tròn ngoại tiếp (O), nội tiếp (I,r) và tiếp xúc ngoài (O1, R1)">
  <figcaption>Hình bài T9/236</figcaption>
</figure>

Giả sử đường tròn $(O_1, R_1)$ tiếp xúc ngoài với đường tròn $(O, R)$ ở $D$ và tiếp xúc với hai tia $AB, AC$ ở $M$ và $N$. Kéo dài $AD$, cắt $(O_1)$ ở $E$, thế thì ta có $OO_1 = OD + DO_1 = R + R_1$, $OA \parallel O_1E$ và $AM^2 = AN^2 = AD \cdot AE$. Do đó ta được:
$$\frac{AD^2}{AM^2} = \frac{AD}{AE} = \frac{OD}{OO_1}, \quad \text{hay là} \quad \frac{AD^2}{AM^2} = \frac{R}{R + R_1}.$$

Chứng minh tương tự, ta được:
$$\frac{BD^2}{BM^2} = \frac{CD^2}{CN^2} = \frac{R}{R + R_1} \left(= \frac{AD^2}{AM^2}\right).$$

Từ đó suy ra:
$$\frac{AD}{AM} = \frac{BD}{BM} = \frac{CD}{CN}. \tag{1}$$

Mặt khác, tứ giác lồi $ABDC$ nội tiếp $(O, R)$ nên ta có (định lý Ptolémé):
$$AB \cdot CD + CA \cdot BD = BC \cdot AD. \tag{2}$$

Từ $(2)$ và $(1)$ ta thu được hệ thức:
$$AB \cdot CN + CA \cdot BM = BC \cdot AM. \tag{3}$$

Ký hiệu độ dài các cạnh của tam giác $ABC$ là $BC = a, CA = b, AB = c$, rồi thay $BM = AM - c$ và $CN = AN - b = AM - b$ vào $(3)$, ta được:
$$AM = AN = \frac{2bc}{b + c - a}. \tag{4}$$

Gọi $L$ là tiếp điểm của $AB$ với đường tròn $(I, r)$ nội tiếp tam giác $ABC$, ta được:
$$\frac{O_1M}{IL} = \frac{AM}{AL}, \quad \text{hay là} \quad \frac{R_1}{r} = \frac{AM}{AL}.$$

Thay $AL = p - a = \dfrac{1}{2}(b + c - a)$ và $AM$ bởi $(4)$, ta được:
$$\frac{R_1}{r} = \frac{4bc}{(b + c - a)^2}.$$

Chứng minh tương tự, ta được:
$$\frac{R_2}{r} = \frac{4ca}{(c + a - b)^2} \quad \text{và} \quad \frac{R_3}{r} = \frac{4ab}{(a + b - c)^2}. \tag{5}$$

Từ các hệ thức $(5)$ này, và theo B.Đ.T. Côsi, ta được:
$$\frac{R_1 + R_2 + R_3}{4r} = \frac{bc}{(b + c - a)^2} + \frac{ca}{(c + a - b)^2} + \frac{ab}{(a + b - c)^2} \ge 3\sqrt[3]{\frac{a^2b^2c^2}{(b + c - a)^2(c + a - b)^2(a + b - c)^2}}. \tag{6}$$

Vì $a, b, c$ là độ dài các cạnh của một tam giác, nên ta có B.Đ.T.:
$$(b + c - a)(c + a - b)(a + b - c) \le abc. \tag{7}$$

*(Đây là một B.Đ.T. quen thuộc, bạn nào chưa biết hãy tự chứng minh.)*

Từ $(6)$ và $(7)$ ta thu được B.Đ.T. cần chứng minh:
$$R_1 + R_2 + R_3 \ge 12r.$$

Dấu đẳng thức xảy ra khi và chỉ khi đồng thời có các đẳng thức $R_1 = R_2 = R_3$ và $b + c - a = c + a - b = a + b - c$, và do đó, khi và chỉ khi tam giác $ABC$ là đều.

**Nhận xét.**
1. Bài toán này có rất nhiều cách giải khác nhau, nhưng tựu trung lại, là cần biểu thị $R_i$ theo $a, b, c$ và $r$ hoặc theo $r$ và các góc $A, B, C$ của tam giác.
2. **Lời giải 2** *(của Đoàn Mạnh Hà, 11CT, PTTH Trần Phú, Hải Phòng).* Hạ $OK \perp AM$ và $OP \perp O_1M$, rồi đặt $AM = t$, ta được $OP = KM = t - \dfrac{c}{2}$, $O_1P = O_1M - OK = R_1 - R\cos C$ và:
   $$\tan\frac{A}{2} = \frac{O_1M}{AM} = \frac{IL}{AL} \implies \tan\frac{A}{2} = \frac{R_1}{t} = \frac{r}{p - a} \quad (\text{trong đó } 2p = a + b + c). \tag{i}$$
   Lại từ tam giác $OO_1P$ vuông ở $P$, ta được:
   $$(R + R_1)^2 = \left(t - \frac{c}{2}\right)^2 + (R_1 - R\cos C)^2 \iff 2RR_1(1 + \cos C) = t(t - c). \tag{ii}$$
   Từ (ii) và (i), ta được:
   $$2R\frac{r}{p - a}(1 + \cos C) = t - c \iff \frac{2Rr}{p - a}\cdot\frac{2p \cdot 2(p - c)}{2ab} = t - c. \tag{iii}$$
   Mặt khác, lại có $S = pr = \dfrac{abc}{4R}$, nên từ (iii) suy ra:
   $$t = c + \left(\frac{p - c}{p - a}\right)c = \frac{bc}{p - a}. \tag{iv}$$
   Do đó, từ (i) và (iv) ta được $\dfrac{R_1}{r} = \dfrac{t}{p - a} = \dfrac{bc}{(p - a)^2}$, hay $\dfrac{R_1}{4r} = \dfrac{bc}{(b + c - a)^2}$ và hai hệ thức nữa tương tự (v). Ta được kết quả như lời giải 1.
3. **Lời giải 3.** Đại đa số các bạn cho lời giải lượng giác, biểu thị được $R_1 = p\tan\dfrac{A}{2}\left(1 + \tan\dfrac{A}{2}\right)$ (và hai hệ thức tương tự), sau đó dùng B.Đ.T. Côsi và các B.Đ.T. $\tan\dfrac{A}{2} + \tan\dfrac{B}{2} + \tan\dfrac{C}{2} \ge \sqrt{3}$, $p \ge 3\sqrt{3}r$.
4. Cần lưu ý thêm rằng hầu hết lời giải đều bỏ qua việc chứng minh chặt chẽ điều kiện xảy ra đẳng thức $R_1 = R_2 = R_3 \iff a = b = c$. Đề nghị các bạn tự chứng minh chi tiết này.

*NGUYỄN ĐĂNG PHÁT*

## Bài T10/236

**Đề bài.** Giả sử $O$ là một điểm nằm trong tứ diện $ABCD$ sao cho $\widehat{BOC} = \widehat{DOA}$, $\widehat{COA} = \widehat{DOB}$ và $\widehat{AOB} = \widehat{DOC}$. Chứng minh rằng, với mọi điểm $M$ trong không gian ta có:
$$MA + MB + MC + MD \ge OA + OB + OC + OD.$$

**Lời giải** *(Dựa theo Trần Huỳnh Thế Khanh, 12A1 PTTH Phạm Thái Bường, Trà Vinh; Đặng Đức Hạnh, 11 Toán, PTTH Phan Bội Châu, Nghệ An và một số bạn khác).*

Trên các tia $OA, OB, OC$ và $OD$ ta lấy lần lượt các vectơ đơn vị $\overrightarrow{OA'}, \overrightarrow{OB'}, \overrightarrow{OC'}$ và $\overrightarrow{OD'}$. Khi đó với giả thiết đã cho ta được $B'C' = D'A'$, $C'A' = D'B'$, $A'B' = D'C'$ và do đó, $A'B'C'D'$ là một tứ diện gần đều nhận $O$ làm tâm mặt cầu ngoại tiếp, đồng thời $O$ cũng là trọng tâm của tứ diện gần đều $A'B'C'D'$ này:
$$\overrightarrow{OA'} + \overrightarrow{OB'} + \overrightarrow{OC'} + \overrightarrow{OD'} = \vec{0}.$$

Suy ra:
$$\vec{P} = \frac{\overrightarrow{OA}}{OA} + \frac{\overrightarrow{OB}}{OB} + \frac{\overrightarrow{OC}}{OC} + \frac{\overrightarrow{OD}}{OD} = \vec{0}.$$

Với mọi điểm $M$ trong không gian, ta có:
$$MA = \frac{MA \cdot OA}{OA} \ge \frac{\overrightarrow{MA} \cdot \overrightarrow{OA}}{OA} = \frac{(\overrightarrow{MO} + \overrightarrow{OA}) \cdot \overrightarrow{OA}}{OA} = OA + \overrightarrow{MO} \cdot \left(\frac{\overrightarrow{OA}}{OA}\right).$$

Dấu đẳng thức đạt được khi và chỉ khi $\overrightarrow{MA} \uparrow\uparrow \overrightarrow{OA}$, cũng tức là:
$$MA = OA + \overrightarrow{MO} \cdot \left(\frac{\overrightarrow{OA}}{OA}\right) \iff M \in \text{tia } [AO).$$

Chứng minh tương tự, ta được:
$$MA + MB + MC + MD \ge OA + OB + OC + OD + \overrightarrow{MO} \cdot \vec{P} = OA + OB + OC + OD.$$

Dấu đẳng thức đạt được khi và chỉ khi đồng thời $M$ thuộc cả bốn tia $[AO), [BO), [CO)$ và $[DO)$, nghĩa là $M$ trùng $O$.

**Nhận xét.**
1. Hầu hết các bạn không chỉ rõ điều kiện xảy ra dấu bằng $M \in \text{tia } [AO)$ mà chỉ nói chung chung $M$ thuộc đường thẳng $OA$, tuy kết quả cuối cùng vẫn đúng ($M \equiv O$).
2. Các bạn có lời giải tốt hơn cả: Đặng Đức Hạnh (Nghệ An), Nguyễn Trung Thành (ĐHSP Vinh), Hoàng Trung Tuyến (Thanh Hóa), Nguyễn Kim Sở (Phú Thọ).
3. Điểm $O$ thỏa mãn điều kiện bài toán cũng là điểm nhìn các mặt của tứ diện $ABCD$ dưới những góc tam diện bằng nhau và cùng hướng: $O(BCD) = O(ADC) = O(DAB) = O(CBA)$. Đây là "điểm To-ri-xe-li" hay "điểm Phécma" (Fermat) của hệ 4 điểm không đồng phẳng.
4. Bạn Nguyễn Văn Tăng (11ACT, ĐHSP Vinh) đề xuất bài toán tổng quát: Tìm điểm $P$ sao cho $\alpha PA + \beta PB + \gamma PC + \delta PD \le \alpha MA + \beta MB + \gamma MC + \delta MD\ (\forall M)$ với $\alpha, \beta, \gamma, \delta$ là 4 số dương cho trước.

*NGUYỄN ĐĂNG PHÁT*

## Bài L1/236

**Đề bài.** Một vật $A$ có khối lượng $m_1 = 1{,}00\text{ kg}$ và một vật $B$ có khối lượng $m_2 = 4{,}10\text{ kg}$ được nối với nhau bằng lò xo có khối lượng không đáng kể. Vật $A$ thực hiện dao động điều hòa theo phương thẳng đứng với biên độ $a = 1{,}6\text{ cm}$ *(bản in gốc ghi $1{,}6\text{ m}$; tính theo $N_{\max} = 60\text{ N}$ và $N_{\min} = 40\text{ N}$ ứng với $a = 1{,}6\text{ cm} = 0{,}016\text{ m}$)* và với tần số góc $\omega = 25\text{ rad/s}$. Hãy tìm giá trị lớn nhất và nhỏ nhất của áp lực của hệ này lên mặt sàn (hình vẽ). Lấy $g = 9{,}8\text{ m/s}^2$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/240/figures/fig-02-l1-236.svg' | relative_url }}" alt="Hình vẽ giải bài L1/236 — Hệ hai vật A, B nối bằng lò xo và sơ đồ lực (a), (b)">
  <figcaption>Sơ đồ hệ vật và phân tích lực bài L1/236</figcaption>
</figure>

**Hướng dẫn giải.** Chọn trục tọa độ hướng thẳng đứng xuống dưới; chọn gốc tọa độ tại vị trí cân bằng của vật $A$. Khi vật $A$ dao động điều hòa ta có:
$$F_{hl} = P_A + F_{dh} = -kx = -m_1\omega^2 a\sin(\omega t + \varphi)$$
trong đó $F_{dh}$ là lực của lò xo tác dụng lên vật $A$, lực này thay đổi cả về độ lớn lẫn chiều:
$$F_{dh} = -m_1 g - m_1 \omega^2 a \sin(\omega t + \varphi). \tag{1}$$

Áp lực $N$ của hệ lên sàn được thực hiện bởi vật $B$, ta có:
$$N = P_B + F'_{dh} \tag{2}$$
trong đó $F'_{dh}$ là lực của lò xo tác dụng lên vật $B$, cũng tức là tác dụng lên sàn. Theo $(1)$ ta có:
$$F'_{dh} = -F_{dh} = m_1 g + m_1 \omega^2 a \sin(\omega t + \varphi). \tag{3}$$

Thay vào $(2)$ ta được:
$$N = (m_1 + m_2)g + m_1 \omega^2 a \sin(\omega t + \varphi). \tag{4}$$

Từ đó, ta thấy:
$$N_{\max} = (m_1 + m_2)g + m_1 \omega^2 a = 60\text{ N} \quad \text{và} \quad N_{\min} = (m_1 + m_2)g - m_1 \omega^2 a = 40\text{ N}.$$

**Nhận xét.** Các em có lời giải gọn và đúng từ Thừa Thiên – Huế, Đà Nẵng, Quảng Nam, Quảng Trị, Nghệ An, Bắc Giang, Đắc Lắc, Hà Tĩnh, Quảng Ngãi, Trà Vinh, Thanh Hóa, Quảng Bình, Phú Thọ, Phú Yên.

*MAI ANH*

## Bài L2/236

**Đề bài.** Cho mạch điện như hình vẽ, trong đó điện dung $C$ và điện trở $R$ có thể thay đổi; độ tự cảm $L = \dfrac{1}{\pi}\text{ H}$; vôn kế nhiệt có điện trở rất lớn. Đặt vào $AB$ hiệu điện thế xoay chiều $u = 220\sqrt{2}\sin 100\pi t\text{ (V)}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/240/figures/fig-02-l2-236-mach.svg' | relative_url }}" alt="Sơ đồ mạch điện bài L2/236">
  <figcaption>Sơ đồ mạch điện bài L2/236</figcaption>
</figure>

1. Với $R = 100\sqrt{3}\ \Omega$, chọn $C$ bằng bao nhiêu để vôn kế có số chỉ lớn nhất. Tìm số chỉ này.
2. Với giá trị nào của $C$ thì số chỉ của vôn kế không đổi khi $R$ biến đổi.

**Hướng dẫn giải.**
1. Vẽ hai giản đồ véc tơ cho đoạn mạch $MB$ và $AB$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/240/figures/fig-02-l2-236-giando.svg' | relative_url }}" alt="Giản đồ véc tơ (1) và (2) bài L2/236">
  <figcaption>Giản đồ véc tơ (1) và (2)</figcaption>
</figure>

Áp dụng định lí hàm số sin ở giản đồ (2):
$$\frac{U}{\sin\beta} = \frac{U_C}{\sin\alpha}, \quad \text{với } \sin\beta = \cos\varphi_1 = \frac{I_R}{I} = \frac{Z_{MB}}{R}.$$

Biết (vì $R \parallel L$):
$$\frac{1}{Z_{MB}^2} = \frac{1}{R^2} + \frac{1}{Z_L^2}, \qquad Z_L = \omega L = 100\ \Omega.$$

Từ đó suy ra $\sin\beta = \cos\varphi_1 = \dfrac{1}{2} \Rightarrow \varphi_1 = \dfrac{\pi}{3}$ và từ $(1)$ có $U_C = 2U\sin\alpha$.

Suy ra $U_{C\max} = 2U = 440\text{ V}$, ứng với $\alpha = \dfrac{\pi}{2}$ $(2)$. Khi đó:
$$U_C^2 = U^2 + U_{MB}^2 \implies Z_C^2 = Z^2 + Z_{MB}^2, \tag{3}$$
trong đó:
$$Z^2 = Z_C^2 + Z_{MB}^2 - 2Z_C Z_{MB}\sin\varphi_1. \tag{4}$$

Từ $(2), (3)$ và $(4)$ rút ra:
$$Z_C = Z_{MB}\frac{2}{\sqrt{3}} = 100\ \Omega \quad \text{và} \quad C = \frac{10^{-4}}{\pi}\text{ F} \approx 31{,}8\ \mu\text{F}.$$

2. Áp dụng định lí cosin ở giản đồ $(2)$:
$$U^2 = U_C^2 + U_{MB}^2\left(1 - 2\frac{Z_C}{Z_L}\right). \tag{5}$$

Vì $U$ cố định, nên muốn cho $U_C$ không đổi khi $R$ biến đổi thì trong $(5)$ không được chứa $U_{MB}$; muốn vậy $1 - 2\dfrac{Z_C}{Z_L} = 0$, rút ra $Z_C = \dfrac{Z_L}{2}$ hay:
$$C = \frac{2}{\omega^2 L} = \frac{2 \cdot 10^{-4}}{\pi}\text{ F} \approx 63{,}7\ \mu\text{F}.$$

**Nhận xét.** Các em có lời giải đúng và gọn từ Phú Yên, Đà Nẵng, Thanh Hóa, Thái Bình, Đắc Lắc, Hà Tây, Quảng Ngãi, Bắc Giang, Nghệ An, Quảng Bình, Hải Dương, Tây Ninh.

*MAI ANH*
