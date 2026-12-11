---
layout: thtt_article
title: "Giải bài kì trước (Các bài T1/232 – T10/232 và L1/232 – L2/232)"
slug: "02-giai-bai-ky-truoc-232"
section: "Giải bài kì trước"
author: "Tòa soạn Toán học và Tuổi trẻ"
issue: 236
month: "02"
year: 1997
magazine_pages: "3–8"
pages: "3–8"
lang: vi
permalink: /thtt/236/02-giai-bai-ky-truoc-232/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/236/photos/giai-bai-ky-truoc.webp' | relative_url }}" alt="Giải bài kì trước — THTT Số 236">
</figure>

## Bài T1/232

**Đề bài.** Cho $a, b$ là hai số tự nhiên thỏa mãn $a^4 = 1996 b^8 - 1$. Chứng minh rằng tích $ab$ là bội của $5$.

**Lời giải.** *(Dựa theo Lê Anh Vinh – Hà Nội, 8A1 Giảng Võ, Q. Ba Đình)*

Nếu $b \vdots 5$ thì hiển nhiên $ab \vdots 5$, còn nếu $b \not\vdots 5$ thì $b^4 - 1 \vdots 5$ vì $b(b^4 - 1) \vdots 5$ (định lí Fermat). Như vậy, ta có:
$$a^4 = 1996 b^8 - 1 = 1995 b^8 + b^8 - 1 = 1995 b^8 + (b^4 + 1)(b^4 - 1),$$
chia hết cho $5$ vì $1995$ và $b^4 - 1$ đều chia hết cho $5$. Suy ra $a \vdots 5$, do đó $ab \vdots 5$.

**Chú ý.** Ta có thể chứng minh không tồn tại hai số tự nhiên $a, b$ như đã cho.

Thật vậy, do $1996 b^8 - 1$ lẻ nên $a^4$ lẻ, suy ra $a$ lẻ, do đó $a^4 \equiv 1 \pmod 4$ $(1)$. Trong khi đó thì $1996 b^8$ chia hết cho $4$ nên $1996 b^8 - 1 \equiv 3 \pmod 4$ $(2)$. Từ $(1)$ và $(2)$ suy ra $a^4 \ne 1996 b^8 - 1$.

**Nhận xét.** Có $324$ bài giải, phần lớn đều giải như trên nhưng không có phần chú ý. Ngoài bạn Lê Anh Vinh, còn có $6$ bạn nữa có nêu phần chú ý (Đinh Hoàng Yến – Hà Nội, Trương Thị Thao – Hà Bắc, Đào Ngọc Minh – Hà Bắc, Đỗ Thị Tuyết Minh – Phú Thọ, Nguyễn Hoạch Trúc Sinh – Qui Nhơn, Phạm Quốc Hùng). Hoan nghênh các bạn có tác phong đào sâu suy kỹ bài toán sau khi đã giải xong và thành thật xin lỗi bạn đọc về điều sơ suất nêu trên trong đề ra.

*Đặng Viễn*

## Bài T2/232

**Đề bài.** Tìm nghiệm nguyên của phương trình sau:
$$y^2 = -2(x^6 - x^3 y - 32).$$

**Lời giải.** *(của Lương Thế Nhân, 8A, chuyên Bạc Liêu, Minh Hải)*

Ta có:
$$y^2 = -2(x^6 - x^3 y - 32) \Leftrightarrow 2x^6 + y^2 - 2x^3 y = 64 \Leftrightarrow (x^3)^2 + (x^3 - y)^2 = 64 = 8^2.$$

Từ đó suy ra ta có:
$$\text{hoặc } \begin{cases} x^3 = 0 \\ (x^3 - y)^2 = 8^2 \end{cases} \quad (1) \qquad \text{hoặc } \begin{cases} (x^3)^2 = 8^2 \\ (x^3 - y)^2 = 0 \end{cases} \quad (2).$$

- Trường hợp $(1)$: $x^3 = 0 \Rightarrow x = 0 \Rightarrow y^2 = 8^2 \Rightarrow y = \pm 8$.
- Trường hợp $(2)$: $(x^3)^2 = 8^2 \Rightarrow x^3 = \pm 8 \Rightarrow x = \pm 2 \Rightarrow y = x^3 = \pm 8$.

Vậy phương trình có $4$ nghiệm nguyên là:
$$(x, y) = (0, 8);\ (0, -8);\ (2, 8);\ (-2, -8).$$

**Nhận xét.** Hầu hết các lời giải gửi đến đều đúng. Rất nhiều bạn ở các tỉnh Hà Bắc, Vĩnh Phú, Hà Tây, Hải Phòng, Nam Định, Thanh Hóa, Nghệ An, Hà Tĩnh, Thừa Thiên – Huế, Quảng Ngãi, Đắk Lắk, Lâm Đồng, Khánh Hòa, TP Hồ Chí Minh, Vĩnh Long, An Giang, Minh Hải có lời giải tốt (tiêu biểu: Đào Ngọc Minh, Lê Văn Hùng, Nguyễn Việt Phương, Hoàng Đình Tuấn, Nguyễn Văn Hoàng, Phạm Bá Trung, Nguyễn Viết Cường, Phạm Nguyên Quý, Hà Quang Đạt, Lưu Minh Ngọc, Đoàn Nguyễn Huy Khôi, Bùi Thanh Mai, Chung Nhân Phú, Lâm Xuân Nhã, Hoàng Thanh Lâm, Phạm Việt Lan, ...).

*Ngô Đạt Tứ*

## Bài T3/232

**Đề bài.** Cho $x, y$ là hai số thực thỏa mãn:
$$x^2 + y^2 = x\sqrt{1 - y^2} + y\sqrt{1 - x^2}.$$
Chứng minh rằng $3x + 4y \le 5$. *(Bản in gốc in nhầm dấu "$=$" thay vì "$\le$".)*

**Lời giải.** Áp dụng bất đẳng thức Bunhiacôpxki:
$$(x^2 + y^2)^2 = \left(x\sqrt{1 - y^2} + y\sqrt{1 - x^2}\right)^2 \le (x^2 + y^2)\bigl(2 - (x^2 + y^2)\bigr) \Leftrightarrow x^2 + y^2 \le 1.$$

Lại có:
$$(3x + 4y)^2 \le (3^2 + 4^2)(x^2 + y^2) \le 25 \Rightarrow 3x + 4y \le 5.$$

Dấu bằng xảy ra $\Leftrightarrow \begin{cases} x^2 + y^2 = 1 \\ x > 0,\ y > 0 \\ \dfrac{x}{3} = \dfrac{y}{4} \end{cases}$, suy ra $x = \dfrac{3}{5},\ y = \dfrac{4}{5}$.

**Nhận xét.** Rất đông các bạn tham gia giải bài toán này. Tất cả đều làm đúng. Một số bạn có lời giải tốt như Dương Thế Nhân (Bạc Liêu), Trương Thị Thao (Hà Bắc), Đoàn Nguyễn Huy Khôi (Lâm Đồng), Dương Tuấn Anh (Hà Tĩnh), Mai Như Ngọc (Thanh Hóa), Nguyễn Thế Vinh (Nam Hà), Hà Quang Chiến (Vĩnh Phú), Dương Thị Thanh Minh (Đắk Lắk), Nguyễn Việt Hòa (Hải Phòng), Đoàn Thanh Tùng (Hà Nội), ...

*Đặng Hùng Thắng*

## Bài T4/232

**Đề bài.** Cho tam giác $ABC$ nội tiếp đường tròn $(O)$, gọi $M$ là trung điểm của $BC$. Trên đường thẳng $BC$ có hai điểm $I, J$ di động luôn luôn đối xứng với nhau qua $M$. Gọi $E, F$ lần lượt là giao điểm thứ hai của $AI, AJ$ với đường tròn $(O)$ và $H$ là trung điểm của $EF$. Tìm quỹ tích điểm $H$.

**Lời giải.** Gọi $N$ là giao điểm thứ hai của tia $AM$ với $(O)^{(*)}$. Với $AB = AC$, dễ dàng thấy quỹ tích cần tìm là các điểm trong của đoạn thẳng $AN$. Với $AB \ne AC$, chẳng hạn $AB < AC$, ta có $EF$ không song song mà cắt $BC$ tại một điểm gọi là $K^{(*)}$. Qua $F$ kẻ đường thẳng song song với $BC$ cắt $AE, AN$ tương ứng tại các điểm $P, Q$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/236/figures/fig-02-t4-232.svg' | relative_url }}" alt="Hình minh họa Bài T4/232 — Quỹ tích trung điểm H của EF">
  <figcaption>Hình minh họa Bài T4/232</figcaption>
</figure>

Ta có:
$$\frac{IM}{PQ} = \frac{AM}{AQ} = \frac{MJ}{QF},$$
mà $IM = IJ$ *(ý là $IM = MJ$)* theo giả thiết nên $PQ = QF$, và $Q$ là trung điểm của $PF$. Hơn nữa, theo giả thiết thì $H$ là trung điểm của $EF$ nên $QH$ là đường trung bình trong $\triangle FPE$, do đó $\widehat{QHF} = \widehat{PEF}$ (đồng vị). Mà $\widehat{PEF} = \widehat{QNF}$ (nội tiếp $(O)$ cùng chắn $\widehat{ACF}$). Suy ra $\widehat{QHF} = \widehat{QNF}$, nên tứ giác $QHNF$ nội tiếp và do đó ta có $\widehat{NHF} = \widehat{NQF}$. Vả lại, $\widehat{NQF} = \widehat{NMC}$ (đồng vị), nên $\widehat{NHF} = \widehat{NMC}$, suy ra tứ giác $NHMK$ nội tiếp $(1)$. Mặt khác do $M, H$ là các trung điểm của $BC, EF$ nên $\widehat{OMK} = 90^\circ = \widehat{OHK}$ và tứ giác $OMKH$ nội tiếp $(2)$.

Từ $(1), (2)$ ta có $5$ điểm $O, M, H, N, K$ nằm trên đường tròn đường kính $OK$. Do $M, N, O$ cố định nên đường tròn đó cố định, và giao điểm thứ hai của nó với đường thẳng $BC$ là $K$ cũng cố định. Gọi $S$ là trung điểm của $OK^{(*)}$, ta có $S$ cố định, $OS$ không đổi, và $H$ thuộc đường tròn $(S; OS)$. Gọi $D$ là giao điểm thứ hai của $(S)$ với $(O)^{(*)}$, do $H$ là trung điểm của dây $EF$ nên nằm bên trong $(O)$, và do đó chỉ nằm trên cung $DON$.

*Đảo lại,* lấy điểm $H_1$ trên cung $DON$, gọi $E_1, F_1$ là các giao điểm của $H_1 K$ với $(O)$ ($F_1$ nằm giữa $H_1, K$), ta có $\widehat{OH_1 K} = 90^\circ$ (nội tiếp $(S)$, chắn đường kính $OK$) nên $H_1$ là trung điểm của $E_1 F_1$. Gọi $I_1$ là giao điểm của $AE_1$ với $BC$, $J'$ là điểm đối xứng với $I_1$ qua $M$; $F'$ là giao điểm thứ hai của tia $AJ'$ với $(O)$. Theo phần thuận ở trên, ta có $F'$ thẳng hàng với $E_1, K$ nên là giao điểm thứ hai của $KE_1$ với $(O)$ và do đó trùng với $F_1$, hay $H_1$ là một điểm của quỹ tích đang xét.

Vậy quỹ tích là cung $DON$ của đường tròn $(S; OS)$ trong đó $K, N, S, D$ được xác định tại các dấu $(*)$.

**Nhận xét.**
1. Có $20$ bạn giải bài này và đều giải đúng với phần lớn lời giải tương tự trên, trong đó nhiều bạn trình bày dài phần đảo do không biết tận dụng phần thuận.
2. Ngoài ra, các bạn Trần Khoa Văn và Trịnh Quốc Chung (Nghệ An, 9A NK Quỳnh Lưu) có lời giải độc đáo: gọi $S$ là giao điểm của tiếp tuyến tại $A$ của $(O)$ với đường thẳng $BC$; $K$ là điểm đối xứng với $S$ qua $M$, suy ra $S, K$ đều cố định, sau đó dùng định lí Ménélaus để chứng minh $E, F, K$ thẳng hàng, từ đó tiếp tục chứng minh như trên.

*Đặng Viễn*

## Bài T5/232

**Đề bài.** Cho hình vuông $ABCD$ nội tiếp đường tròn tâm $O$ bán kính $R$. Chứng minh rằng với mọi điểm $M$ thuộc $(O, R)$ ta có tổng $MA^4 + MB^4 + MC^4 + MD^4$ là một hằng số.

**Lời giải.** Nối $M$ với $A$, $M$ với $C$ ta có $\widehat{AMC} = 90^\circ$. Theo định lí Pitago ta có:
$$MA^2 + MC^2 = AC^2 = (2R)^2 = 4R^2 \Rightarrow (MA^2 + MC^2)^2 = 16R^4.$$
Do đó:
$$MA^4 + MC^4 = 16R^4 - 2MA^2 \cdot MC^2 \quad (1).$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/236/figures/fig-02-t5-232.svg' | relative_url }}" alt="Hình minh họa Bài T5/232 — Hình vuông ABCD nội tiếp đường tròn (O, R) và điểm M">
  <figcaption>Hình minh họa Bài T5/232</figcaption>
</figure>

$\triangle AMC$ vuông nên nếu hạ $ME \perp AC$ ta có $MA \cdot MC = ME \cdot AC = ME \cdot 2R$ (cùng bằng $2S_{\triangle AMC}$) $\Rightarrow MA^2 \cdot MC^2 = 4R^2 \cdot ME^2$. Thay vào $(1)$ ta có:
$$MA^4 + MC^4 = 16R^4 - 8R^2 \cdot ME^2.$$

Tương tự, hạ $MF \perp BD$ có:
$$MB^4 + MD^4 = 16R^4 - 8R^2 \cdot MF^2.$$

Cộng theo vế hai đẳng thức sau cùng ta được:
$$MA^4 + MB^4 + MC^4 + MD^4 = 32R^4 - 8R^2(ME^2 + MF^2) \quad (2).$$

Do $MEOF$ là hình chữ nhật nên $ME^2 + MF^2 = MO^2 = R^2$. Thay vào $(2)$ ta có:
$$MA^4 + MB^4 + MC^4 + MD^4 = 24R^4 = \text{const}.$$

**Nhận xét.** Rất đông các bạn học sinh trên khắp cả nước (Tuyên Quang, Yên Bái, Thái Nguyên, Hòa Bình, Phú Thọ, Vĩnh Phúc, Bắc Ninh, Hà Tây, Hải Dương, Quảng Ninh, Hải Phòng, Hà Nội, Nam Định, Thanh Hóa, Nghệ An, Hà Tĩnh, Quảng Bình, Thừa Thiên – Huế, Đà Nẵng, Quảng Ngãi, Bình Định, Phú Yên, Khánh Hòa, Đắk Lắk, Lâm Đồng, TP HCM, An Giang, Vĩnh Long, Bạc Liêu, Sóc Trăng) đã giải tốt bài toán này.

*Vũ Kim Thủy*

## Bài T6/232

**Đề bài.** Tìm tất cả các giá trị của $m$ để hệ:
$$\begin{cases} x^3 - mx - y = 0 \\ y^3 - my + x = 0 \end{cases} \quad (1)$$
có $5$ nghiệm ($m, x, y$ là các số thực).

**Lời giải.** *(của bạn Hán Văn Thắng 12A Đào Duy Từ, Thanh Hóa)*

Hệ luôn có nghiệm $(0, 0)$. Nếu $x \ne 0$ thì $y \ne 0$ (và ngược lại).

Từ hệ suy ra $x^4 + y^4 = m(x^2 + y^2) \Rightarrow m > 0$ nếu $x \ne 0, y \ne 0$.

Vậy bài toán tương đương với: Tìm $m > 0$ để hệ có $4$ nghiệm $(x, y)$ khác không. Thế $y = x^3 - mx$ vào phương trình thứ hai của hệ dẫn đến:
$$x^2(x^2 - m)^3 - m(x^2 - m) + 1 = 0 \quad (2).$$

Đặt $t = x^2 - m$. $(2)$ tương đương với:
$$\begin{cases} t^4 + mt^3 - mt + 1 = 0 \\ t > -m \end{cases} \quad (3).$$

Đặt $u = t - \dfrac{1}{t}$, $(3)$ trở thành:
$$u^2 + mu + 2 = 0 \quad (4).$$

Ta phải có $\Delta \ge 0 \Rightarrow m \ge 2\sqrt{2}$. Khi đó $(4)$ có hai nghiệm:
$$u_1 = \frac{-m + \sqrt{m^2 - 8}}{2} \quad \text{và} \quad u_2 = \frac{-m - \sqrt{m^2 - 8}}{2}.$$

Xét phương trình $t - \dfrac{1}{t} = u_1 \Leftrightarrow f(t) = 2t^2 - (\sqrt{m^2 - 8} - m)t - 2 = 0 \quad (5)$ và phương trình $t - \dfrac{1}{t} = u_2 \Leftrightarrow g(t) = 2t^2 + (\sqrt{m^2 - 8} + m)t - 2 = 0 \quad (6)$.

Ta có:
$$f(-m)f(0) = -2\bigl(m^2 + m\sqrt{m^2 - 8} - 2\bigr) < 0,$$
$$g(-m)g(0) = -2\bigl(m^2 - m\sqrt{m^2 - 8} - 2\bigr) < 0.$$

Vậy phương trình $(5)$ có hai nghiệm phân biệt $-m < t_1 < 0 < t_2$, phương trình $(6)$ có hai nghiệm phân biệt $-m < t_3 < 0 < t_4$.

Ứng với mỗi $t$ sẽ có hai giá trị của $x = \pm\sqrt{t + m}$. Thành thử để hệ $(1)$ có $4$ nghiệm khác không ta phải có $t_1 = t_3,\ t_2 = t_4 \Leftrightarrow u_1 = u_2 \Leftrightarrow m = 2\sqrt{2}$. Thử lại thấy đúng.

**Nhận xét.** Lời giải của bạn Thắng là tự nhiên, ngắn gọn và hiệu quả. Các bạn có lời giải tốt khác gồm Trần Huỳnh Thế Khanh (Trà Vinh), Phạm Tuấn Anh (Vinh), Hà Duy Hưng (Hải Phòng), Nguyễn Đặng Hiền (Đồng Tháp), Đào Xuân Vinh (Thừa Thiên – Huế), Đặng Đức Hạnh (Nghệ An).

*Đặng Hùng Thắng*

## Bài T7/232

**Đề bài.** Chứng minh rằng với mọi $x \in \mathbb{R}$ ta có:
$$|\sin^{1995} x + \cos x| < \frac{5}{4}.$$

**Lời giải.** *(của nhiều bạn)*

Vì $|\sin x| \le 1\ \forall x \in \mathbb{R}$ nên $|\sin^{1995} x| \le \sin^2 x\ \forall x \in \mathbb{R}$. Từ đó, suy ra:
$$|\sin^{1995} x + \cos x| \le |\sin^{1995} x| + |\cos x| \le \sin^2 x + |\cos x| = 1 - \cos^2 x + |\cos x| = \frac{5}{4} - \left(|\cos x| - \frac{1}{2}\right)^2 \le \frac{5}{4} \quad (1).$$

Dấu "$=$" ở $(1)$ xảy ra chỉ khi:
$$\begin{cases} |\sin^{1995} x| = \sin^2 x \\ |\cos x| = \dfrac{1}{2} \end{cases} \Leftrightarrow \left[\begin{array}{l} \begin{cases} \sin x = 0 \\ |\cos x| = \dfrac{1}{2} \end{cases} \\ \begin{cases} |\sin x| = 1 \\ |\cos x| = \dfrac{1}{2} \end{cases} \end{array}\right. \quad (I).$$

Dễ thấy không có $x$ thỏa $(I)$ và vì thế dấu "$=$" ở $(1)$ không thể xảy ra. Từ đó ta có đpcm.

**Nhận xét.**
1. Nhiều bạn chứng minh không chặt chẽ việc ở $(1)$ không thể có dấu "$=$". Không ít bạn đã mắc phải sai lầm về kiến thức cơ bản, như: "Từ $a < b$ suy ra $|a| < |b|$", ...
2. Nhiều bạn ở Đồng Tháp, Đà Nẵng, Huế, Quảng Ngãi, Quảng Bình, Nghệ An, Thanh Hóa, Nam Định, Hòa Bình, Hà Nội, Hải Dương, Hà Bắc, Phú Thọ, Vĩnh Phúc có lời giải đúng và ngắn gọn (tiêu biểu: Nguyễn Đăng Triều, Nguyễn Hoàng Thành, Nguyễn Trần Mạnh Quân, Võ Thị Minh Thư, Phan Thị Minh Nguyệt, Trần Khoa Văn, Lê Đức Thịnh, Nguyễn Trường Giang, Đỗ Thị Thu Hà, Nguyễn Trọng Hồng, Phùng Đức Tuấn, Nguyễn Xuân Thu, Nguyễn Văn Bản, Cao Thế Thụ, ...).
3. Bằng phương pháp của lời giải trên, một số bạn đã chứng minh được rằng: "Với $m, n \in \mathbb{N}^*$, $m \ge 2$, và với mọi $x \in \mathbb{R}$ ta luôn có $|\sin^m x + \cos^n x| \le \dfrac{5}{4}$".

*Nguyễn Khắc Minh*

## Bài T8/232

**Đề bài.** Cho song ánh $f: \mathbb{N} \to \mathbb{N}$. Chứng minh rằng tồn tại vô số bộ $(a, b, c)$ với $a, b, c \in \mathbb{N}$ thỏa điều kiện: $a < b < c$ và $2f(b) = f(a) + f(c)$.

**Lời giải.** *(theo Đinh Trung Hoàng, 11CT ĐHTH Huế)*

Do $f$ là song ánh từ $\mathbb{N}$ đến $\mathbb{N}$ nên dễ thấy, phải tồn tại $n \in \mathbb{N}^*$ sao cho $\max\{f(0), f(1), \dots, f(n)\} = f(a)$ với $0 < a \le n,\ a \in \mathbb{N}^*$. Từ đó suy ra $\exists a \in \mathbb{N}^*$ sao cho:
$$f(a) > f(m) \quad \forall m = \overline{0, a - 1} \quad (1).$$

Tiếp theo, ta sẽ chứng minh rằng với $a \in \mathbb{N}^*$ và thỏa $(1)$ sẽ $\exists b \in \mathbb{N}^*$ sao cho $a < b$ và $f(b) > f(m)\ \forall m = \overline{0, b - 1}$ $(2)$. Thật vậy, với $a \in \mathbb{N}^*$ sẽ $\exists b_0 \in \mathbb{N}^*$ sao cho $f(b_0) > f(a)$ $(*)$ và do $a$ thỏa $(1)$ nên từ $(*)$ suy ra $a < b_0$ $(**)$. Xét tập $T$ gồm tất cả các số $b_0 \in \mathbb{N}^*$ và thỏa $(*), (**)$. Do $f$ là song ánh từ $\mathbb{N}$ đến $\mathbb{N}$ nên sẽ tồn tại $b = \min\limits_{b_0 \in T} b_0$. Hiển nhiên ta có $a < b$ và $f(b) > f(m)\ \forall m = \overline{0, b - 1}$. Tóm lại, $(2)$ được chứng minh.

Từ $(1)$ và $(2)$ suy ra tồn tại dãy tăng ngặt $\{a_n\}_{n=1}^{\infty}$ thỏa đồng thời các điều kiện sau:
- (i) $a_n \in \mathbb{N}^*\ \forall n \in \mathbb{N}^*$.
- (ii) $f(a_n) > f(m)\ \forall m = \overline{0, a_n - 1}$.

Xét $k$ bất kì thuộc $\mathbb{N}^*$. Từ $a_k < a_{k+1}$ và (ii) suy ra $f(a_{k+1}) > f(a_k) \Rightarrow f(a_{k+1}) = f(a_k) + m$ $(3)$, với $m \in \mathbb{N}^*$. Vì $f$ là song ánh từ $\mathbb{N}$ đến $\mathbb{N}$ nên $\exists c$ sao cho $f(c) = f(a_{k+1}) + m$ $(4)$, hơn nữa do (ii) nên $a_{k+1} < c$. Từ $(3)$ và $(4)$ suy ra:
$$2f(a_{k+1}) = f(a_k) + f(c) \quad \text{với } a_k < a_{k+1} < c.$$
*(Chú thích: bản in gốc ghi nhầm $2f(a_k) = f(a_{k+1}) + f(c)$; từ $(3)$ và $(4)$ ta có đúng $2f(a_{k+1}) = f(a_k) + f(c)$.)*

Điều vừa nhận cho thấy tồn tại vô số bộ $(a, b, c)$ với $a, b, c \in \mathbb{N}$ và $a < b < c$, $2f(b) = f(a) + f(c)$ (đpcm).

**Nhận xét.**
1. Chỉ có ba bạn: Đ. T. Hoàng; Lê Quang Nẫm (11CT PTNK ĐHQG TP. Hồ Chí Minh) và Nguyễn Phước Hiệp (12A2 PTTH Nguyễn Duy Hiệu – Điện Bàn – Quảng Nam) cho lời giải đúng.
2. Một số bạn cho lời giải sai. Chẳng hạn, có bạn khẳng định rằng "do $f$ là song ánh từ $\mathbb{N}$ đến $\mathbb{N}$ nên $f$ đơn điệu trên $\mathbb{N}$" (?!).

*Nguyễn Khắc Minh*

## Bài T9/232

**Đề bài.** Cho bốn điểm $A_i\ (i = 1, 2, 3, 4)$ cùng nằm trên một đường tròn $(O)$. Gọi $(T_i)$ là tam giác xác định bởi ba trong bốn điểm trên, trừ điểm $A_i$. Chứng minh rằng bốn đường tròn Ơle của bốn tam giác $(T_i)$, bốn đường thẳng Simson của các điểm $A_i$ đối với bốn tam giác $(T_i)$ cùng đi qua một điểm.

**Lời giải.** Gọi $G$ là trọng tâm của tứ điểm $\{A_1, A_2, A_3, A_4\}$ và $H_i$ là trực tâm của tam giác $(T_i)$ có các đỉnh là $A_j, A_k, A_l$; với $i = 1, 2, 3, 4$ và $\{i, j, k, l\} = \{1, 2, 3, 4\}$. Thế thì ta có:
$$\overrightarrow{OH_i} = \overrightarrow{OA_j} + \overrightarrow{OA_k} + \overrightarrow{OA_l} \quad (1)$$
do đó:
$$\overrightarrow{OA_i} + \overrightarrow{OH_i} = \overrightarrow{OA_1} + \overrightarrow{OA_2} + \overrightarrow{OA_3} + \overrightarrow{OA_4} = 4\overrightarrow{OG} = 2\overrightarrow{OO'} \quad (\forall i) \quad (2)$$
trong đó $O' = D_G(O)$, đối xứng của $O$ qua $G$. Hệ thức vectơ $(2)$ chứng tỏ rằng đoạn thẳng $A_i H_i$ nhận điểm $O'$ (đối xứng với $O$ qua $G$) làm trung điểm; nói khác đi là bốn đoạn thẳng $A_i H_i$ đồng quy tại trung điểm chung $O'$ và ta có:
$$\overrightarrow{H_i O'} = \frac{1}{2} \overrightarrow{H_i A_i} \quad (3).$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/236/figures/fig-02-t9-232.svg' | relative_url }}" alt="Hình minh họa Bài T9/232 — Bốn đường tròn Ơle và bốn đường thẳng Simson đồng quy tại O'">
  <figcaption>Hình minh họa Bài T9/232</figcaption>
</figure>

Ta lại biết rằng tâm $\omega_i$ của đường tròn Ơle của tam giác $T_i\ (A_j A_k A_l)$ là trung điểm của đoạn thẳng $OH_i$, nối tâm $O$ đường tròn ngoại tiếp với trực tâm $H_i$ của tam giác $T_i$, nghĩa là:
$$\overrightarrow{H_i \omega_i} = \frac{1}{2} \overrightarrow{H_i O} \quad (4).$$

Từ $(3)$ và $(4)$ suy ra: phép vị tự $V_{H_i}^{k=\frac{1}{2}}$ tâm $H_i$, tỷ số vị tự $k = \dfrac{1}{2}$ biến đường tròn $(O)$ thành đường tròn $(\omega_i)$; mà $(O)$ đi qua $\{A_i\}$ nên $(\omega_i)$ đi qua $O'$. Vậy:

*Bốn đường tròn Ơle $(\omega_i)$ của các tam giác $(T_i)$ cùng đi qua $O' = D_G(O)$.*

Bây giờ, gọi $B_i, B'_i$ và $B''_i$ là điểm đối xứng của điểm $A_i$ lần lượt qua các đường thẳng $A_j A_k,\ A_k A_l$ và $A_l A_j$ chứa các cạnh của tam giác $(T_i)$, thế thì các điểm này thẳng hàng trên đường thẳng Stâyne (Steiner) $\sigma_i$ vị tự của đường thẳng Simson $\Delta_i$ của $A_i$ đối với tam giác $(T_i)$. Để chứng minh $\Delta_i$ đi qua $O'$, ta chứng minh $\sigma_i$ đi qua $H_i$. Thật vậy, trực tâm $H_i$ của $(T_i)$, điểm $B_i$ đối xứng của $A_i$ qua $(A_j A_k)$ và các điểm $A_j, A_k$ cùng nằm trên đường tròn đối xứng với đường tròn $(O)$ qua đường thẳng $A_j A_k$. Hoàn toàn tương tự, $H_i$ và điểm $B'_i$ đối xứng của $A_i$ qua $(A_k A_l)$ cùng nằm trên đường tròn đối xứng với đường tròn $(O)$ qua đường thẳng $A_k A_l$.

Từ đó, sử dụng góc có hướng giữa hai đường thẳng, ta được:
$$(H_i B_i, H_i A_k) = (A_k B_i, A_j A_k) = (A_j A_k, A_j A_i) \pmod{\pi} \quad (5)$$
và:
$$(H_i B'_i, H_i A_k) = (A_l B'_i, A_l A_k) = (A_l A_k, A_l A_i) \pmod{\pi} \quad (6).$$

Lại vì $A_i, A_j, A_k$ và $A_l$ cùng nằm trên đường tròn $(O)$ nên có:
$$(A_j A_k, A_j A_i) = (A_l A_k, A_l A_i) \pmod{\pi} \quad (7).$$

Bởi vậy ta được:
$$(H_i B_i, H_i A_k) = (H_i B'_i, H_i A_k) \pmod{\pi} \quad (8).$$

Từ đó suy ra hai đường thẳng $(H_i B_i)$ và $(H_i B'_i)$ phải trùng nhau; nói khác đi là, $H_i$ nằm trên đường thẳng Stâyne $\sigma_i$ chứa các điểm $B_i, B'_i$ và $B''_i$. Đường thẳng Simson $\Delta_i$ của điểm $A_i$ đối với $(T_i)$ là ảnh của đường thẳng Stâyne $\sigma_i$ trong phép vị tự $V_{A_i}^{k=\frac{1}{2}}$ tâm $A_i$, tỉ số $k = \dfrac{1}{2}$; mà $\sigma_i$ đi qua $H_i$ nên $\Delta_i$ đi qua điểm $O' = V_{A_i}^{\frac{1}{2}}(H_i)$, ảnh của $H_i$ trong phép vị tự đó. Vậy bốn đường thẳng Simson $\Delta_i$ cùng đi qua $O'$.

**Nhận xét.**
1. Lời giải trên đây sử dụng kiến thức lớp 10, là sự kết hợp giữa phương pháp vectơ và phương pháp biến hình, cùng góc có hướng giữa hai đường thẳng nên vừa sáng sủa, ngắn gọn vừa không phụ thuộc vào hình vẽ.
2. Về cơ bản, có thể giải bài toán trên chỉ cần kiến thức hình học THCS nhưng thường dài dòng, rườm rà.
3. Các bạn nên cố gắng sử dụng thành thạo góc có hướng giữa hai đường thẳng vào những bài toán liên quan đến bốn điểm đồng viên, các đường tròn đồng quy.

*Nguyễn Đăng Phất*

## Bài T10/232

**Đề bài.** Trong không gian cho ba tia $Ox, Oy, Oz$ và ba điểm $A, B, C$ cố định ($\ne O$) lần lượt nằm trên ba tia đó. Giả sử $\{a_n\}$ là một cấp số cộng có $a_1 > 0$, công sai $d > 0$. Với mỗi số nguyên dương $n$, trên $Ox, Oy, Oz$ lần lượt lấy các điểm $A_n, B_n, C_n$ sao cho:
$$OA = a_n OA_n,\quad OB = a_{n+1} OB_n,\quad OC = a_{n+2} OC_n.$$
Chứng minh rằng:
1. Các đường thẳng $A_n B_n,\ B_n C_n$ và $C_n A_n$ lần lượt đi qua các điểm $I, J$ và $K$ cố định.
2. Ba điểm $I, J, K$ thẳng hàng.

**Lời giải.** *(Dựa theo Phùng Đức Tuấn, 11CT, PTNK Hải Dương)*

1. Trước hết, xin nhắc lại rằng: Nếu $X$ và $Y$ là hai điểm phân biệt thì cần và đủ để đường thẳng $(XY)$ đi qua điểm $S$ là có hai số thực $x$ và $y$ thỏa mãn các điều kiện sau:
$$(XY) \ni S \Leftrightarrow \exists x, y \in \mathbb{R}: \begin{cases} \overrightarrow{OS} = x\overrightarrow{OX} + y\overrightarrow{OY} \\ x + y = 1 \end{cases} \quad (\forall O) \quad (1).$$

Theo giả thiết, ta có: $a_{n+1} = a_n + d$ hay là $a_{n+1} - a_n = d$, cũng tức là $\dfrac{a_{n+1}}{d} - \dfrac{a_n}{d} = 1$. Bởi vậy nếu $I$ là điểm được xác định bởi hệ thức vectơ:
$$\overrightarrow{OI} = \frac{a_{n+1}}{d}\overrightarrow{OB_n} - \frac{a_n}{d}\overrightarrow{OA_n} \quad (2)$$
thì $(A_n B_n) \ni I$. Nhưng theo giả thiết lại có $\overrightarrow{OA} = a_n\overrightarrow{OA_n},\ \overrightarrow{OB} = a_{n+1}\overrightarrow{OB_n}$ nên ta được:
$$\overrightarrow{OI} = \frac{\overrightarrow{OB} - \overrightarrow{OA}}{d} = \frac{\overrightarrow{AB}}{d} \quad (3).$$

Vậy là: với mọi $n$ nguyên dương, đường thẳng $A_n B_n$ luôn đi qua một điểm $I$ cố định, được xác định bởi hệ thức $(3)$.

Chứng minh tương tự, ta thấy rằng: với mọi $n$ nguyên dương các đường thẳng $B_n C_n$ và $C_n A_n$ cũng lần lượt đi qua các điểm cố định $J$ và $K$ được xác định bởi các hệ thức sau đây:
$$\overrightarrow{OJ} = \frac{1}{d}\overrightarrow{BC} \quad \text{và} \quad \overrightarrow{OK} = \frac{1}{2d}\overrightarrow{AC}.$$

2. Từ kết quả trên ta có:
$$\overrightarrow{OK} = \frac{1}{2d}(\overrightarrow{AB} + \overrightarrow{BC}) = \frac{1}{2}(\overrightarrow{OI} + \overrightarrow{OJ}) \quad \text{hay là } 2\overrightarrow{OK} = \overrightarrow{OI} + \overrightarrow{OJ}.$$

Đẳng thức này chứng tỏ không những ba điểm $I, J, K$ thẳng hàng mà $K$ còn là trung điểm của đoạn $IJ$.

Cũng từ chứng minh trên, ta có nhận xét thêm rằng nếu ba tia $Ox, Oy$ và $Oz$ không đồng phẳng (tức là ba cạnh của một góc tam diện) thì mặt phẳng $(A_n B_n C_n)$ luôn đi qua một đường thẳng cố định $\Delta$ (chứa ba điểm thẳng hàng $I, J$ và $K$).

**Nhận xét.**
1. Trên đây là lời giải sử dụng phương pháp vectơ triệt để, ngắn gọn.
2. Ngoài cách giải trên, bài toán này còn có nhiều cách giải khác (như dùng định lí Ménélaus, định lí Talet hoặc tọa độ), nhưng lời giải thường dài hơn.

*Nguyễn Đăng Phất*

## Bài L1/232

**Đề bài.** Trên đỉnh $C$ của một mặt bán cầu bán kính $R = 1\,\text{m}$, có đặt một viên bi nhỏ $B$ có khối lượng $m_B = 2\,\text{kg}$. Một con lắc đơn có chiều dài $l = 1\,\text{m}$, khối lượng quả cầu $A$ là $m_A = 1\,\text{kg}$. Kéo $A$ để dây treo hợp với phương thẳng đứng một góc $\alpha = 60^\circ$ (xem hình) rồi buông không có vận tốc đầu. Sau va chạm $B$ trượt đến vị trí $M$ ($\beta = 30^\circ$) thì rời khỏi bán cầu. Tìm lực căng dây treo khi vật $A$ đến vị trí cao nhất sau va chạm. Lấy $g = 10\,\text{m/s}^2$ và bỏ qua lực cản không khí và ma sát.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/236/figures/fig-02-l1-232.svg' | relative_url }}" alt="Hình minh họa Bài L1/232 — Con lắc đơn A va chạm viên bi B trên đỉnh bán cầu">
  <figcaption>Hình minh họa Bài L1/232</figcaption>
</figure>

**Hướng dẫn giải.** Áp dụng định luật bảo toàn cơ năng tìm được vận tốc của $A$ trước va chạm $v_0 = \sqrt{2gl(1 - \cos\alpha)} = \sqrt{10}\,\text{m/s}$. Áp dụng định luật bảo toàn động lượng và bảo toàn năng lượng (tại $C$ và tại $M$), với chú ý rằng tại $M$ phản lực của mặt bán cầu bằng không, suy ra hệ thức giữa vận tốc của $A$ sau va chạm ($v_{1x}$) và của $B$ sau va chạm ($v_2$), và khi rời khỏi mặt cầu ($v$):
$$v_{1x} = v_0 - 2v_2 \quad (1);\qquad gR + \frac{v_2^2}{2} = gR\cos\beta + \frac{v^2}{2} \quad (2);\qquad \text{và } v^2 = gR\cos\beta.$$
*(Chú thích: từ $m_A v_0 = m_A v_{1x} + m_B v_2$ với $m_A = 1\,\text{kg}, m_B = 2\,\text{kg}$, ta có $v_{1x} = v_0 - 2v_2$; bản in gốc in thiếu hệ số $2$ trước $v_2$.)*

Từ đó $v_2 = \sqrt{3gR\cos\beta - 2gR} \approx 2{,}45\,\text{m/s}$ *(bản in gốc ghi $v_2 \approx 6\,\text{m/s}$ và $v_{1x} = -2{,}8\,\text{m/s}$)*: quả cầu $A$ giật lùi lại. Gọi $\gamma$ là góc lệch lớn nhất của $A$ sau va chạm, áp dụng định luật bảo toàn cơ năng tìm được:
$$mgl(1 - \cos\gamma) = \frac{mv_{1x}^2}{2} \quad (\text{đặt } m_A = m).$$

Từ đó lực căng dây tại vị trí đang xét (vị trí cao nhất sau va chạm) bằng:
$$T = mg\cos\gamma = m\left(g - \frac{v_{1x}^2}{2l}\right) \approx 6{,}1\,\text{N} \quad (\text{bản in gốc ghi } m\left(gl - \frac{v_{1x}^2}{2}\right) \approx 12\,\text{N}).$$

**Nhận xét.** Các em có lời giải tương đối đúng: Hà Thị Thọ (11C chuyên Thái Bình), Lê Thanh Minh (12CL Quốc học Huế), Phạm Vũ Hoài (11L Lê Hồng Phong, Nam Định), Nguyễn Anh Đức (11L PTTH Năng khiếu, Hà Tĩnh).

*Mai Anh*

## Bài L2/232

**Đề bài.** Cho mạch điện một chiều như hình vẽ. Trong đó $E = 12\,\text{V}$, điện trở trong của nguồn không đáng kể.
$$R_1 = R_2 = R_3 = R_4 = R_5 = 1\,\Omega; \qquad R_6 = 4\,\Omega; \qquad R_7 = R_8 = R_9 = R_{10} = 2\,\Omega;$$
$$C_1 = 4\,\mu\text{F}; \qquad C_2 = 6\,\mu\text{F}.$$
Các ampe kế có điện trở không đáng kể. Hãy tính:
a) Số chỉ của các ampe kế.
b) Điện tích của các tụ điện.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/236/figures/fig-02-l2-232.svg' | relative_url }}" alt="Hình minh họa Bài L2/232 — Mạch điện một chiều gồm mạch cầu cân bằng, ampe kế và tụ điện">
  <figcaption>Hình minh họa Bài L2/232</figcaption>
</figure>

**Hướng dẫn giải.** Vẽ lại mạch điện, sẽ thấy $ABCE$ là mạch cầu cân bằng vì:
$$\frac{R_1}{R_2 + R_3} = \frac{R_4 + R_5}{R_6};$$
suy ra $I_7 = 0$ và:
$$R_{CE} = \frac{(R_1 + R_4 + R_5)(R_2 + R_3 + R_6)}{R_1 + R_2 + R_3 + R_4 + R_5 + R_6} = 2\,\Omega.$$

Điện trở mạch ngoài là:
$$R = R_8 + R_9 + R_{10} + R_{CE} = 8\,\Omega.$$
Vì $r = 0$, nên dòng điện mạch chính $I = \dfrac{E}{R} = 1{,}5\,\text{A}$.

a) Vì $\dfrac{I_1}{I_2} = \dfrac{R_2 + R_3 + R_6}{R_1 + R_4 + R_5} = 2$ nên $I_1 = \dfrac{2I}{3} = 1\,\text{A}$ (số chỉ ampe kế $A_1$) và $I_2 = \dfrac{I}{3} = 0{,}5\,\text{A}$ (số chỉ ampe kế $A_2$).

b) $V_{FG} = I_2(R_3 + R_6) + I R_8 = 5{,}5\,\text{V}$, do đó điện tích của tụ $C_2$: $q_2 = C_2 V_{FG} = 33\,\mu\text{C}$.

$V_{DH} = I_1 R_5 + I(R_8 + R_9) = 7\,\text{V}$, do đó điện tích của tụ $C_1$: $q_1 = C_1 V_{DH} = 28\,\mu\text{C}$.

**Nhận xét.** Nhiều em ở Trà Vinh, Nghệ An, Hải Dương, Phú Thọ, Quảng Ngãi, Phú Yên, Lâm Đồng, Đà Nẵng, Thái Bình, Quảng Bình, Thanh Hóa, Bắc Ninh, Hải Phòng, Long An, Cà Mau có lời giải đúng và gọn (tiêu biểu: Huỳnh Thế Khanh, Nguyễn Đức Công, Lê Hồng Hà, Nguyễn Hồng Phong, Cù Sĩ Thắng, Trịnh Ngọc Thành, Đàm Hữu Thu, Trần Đức Minh, Hoàng Trường Sơn, Lí Minh Hiểu, Trần Mai Sơn Hà, Trịnh Minh Tuấn, Nguyễn Trần Thu, Phạm Văn Tập, Tăng Hoàng Yến, Trần Hữu Lực, Nguyễn Thanh Vũ).

*Mai Anh*

## Hộp thư

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/236/photos/hop-thu.webp' | relative_url }}" alt="Hộp thư — THTT Số 236">
</figure>

Vừa qua, *Toán học và Tuổi trẻ* đã nhận được bài của nhiều cộng tác viên và bạn đọc trên khắp cả nước (Vũng Tàu, Đà Nẵng, Gia Lai, Bình Định, Hà Nội, Nam Định, Nghệ An, Bình Thuận, Thanh Hóa, TP Hồ Chí Minh, Thái Bình, Ninh Bình, Hải Dương, ... — trong đó có các tác giả quen thuộc như Phạm Hùng, Lê Hải Khôi, Trần Văn Nhung, Đoàn Thế Phiệt, Lê Quốc Hán, Ngô Quang Hòa, Phùng Đức Tuấn, ...).

Chúng tôi đang nghiên cứu để sử dụng dần các bài cho các số tạp chí tới. *Toán học và Tuổi trẻ* đang chuẩn bị mở thêm các chuyên mục mới và tăng trang khi có điều kiện. Mong nhận được thêm sáng kiến của các bạn. Xin chân thành cảm ơn và mong các bạn tiếp tục cộng tác.

*Toán học và Tuổi trẻ*
