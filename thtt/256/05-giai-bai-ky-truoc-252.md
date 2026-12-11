---
layout: thtt_article
title: "Giải bài kì trước (Các bài T1/252 – T10/252 và L1/252 – L2/252)"
slug: "05-giai-bai-ky-truoc-252"
section: "Giải bài kì trước"
author: "Nhiều tác giả"
issue: 256
month: "10"
year: 1998
magazine_pages: "5–15"
pages: "5–15"
lang: vi
permalink: /thtt/256/05-giai-bai-ky-truoc-252/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/256/photos/banner-giai-bai-ki-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kì trước">
</figure>

## Bài T1/252

**Đề bài.** Chứng minh rằng trong $12$ số nguyên tố phân biệt luôn luôn chọn ra được $6$ số, gọi là $a_1, a_2, \dots, a_6$ sao cho:
$$(a_1 - a_2)(a_3 - a_4)(a_5 + a_6) \mathrel{\vdots} 1800.$$

**Lời giải** *(của bạn Nguyễn Tuấn Dương, 8A Nguyễn Trãi, Hải Dương)*.

Trong $12$ số nguyên tố đã cho có ít nhất $9$ số lớn hơn $5$. Ta hãy kí hiệu chúng là $a_1, a_2, \dots, a_9$.

i) $9$ số trên khi chia cho $3$ có dư $1$ hoặc $2$. Vậy phải tồn tại ít nhất $5$ số đồng dư với nhau $\pmod 3$. $5$ số này sẽ có ít nhất hai số, kí hiệu là $a_1, a_2$, mà $a_1 \equiv a_2 \pmod 5$ (vì nhiều nhất chỉ có $4$ số dư là $1, 2, 3, 4$). Vậy $a_1 - a_2 \mathrel{\vdots} 15 = 3 \times 5$. Mà $a_1 - a_2 \mathrel{\vdots} 2$ nên $a_1 - a_2 \mathrel{\vdots} 30$.

ii) Xét $7$ số còn lại. Tồn tại $4$ số đồng dư với nhau $\pmod 3$. Đem $4$ số này chia cho $5$. Nếu có hai số, chẳng hạn $a_3, a_4$ sao cho $a_3 \equiv a_4 \pmod 5$ thì tương tự như i) ta có $a_3 - a_4 \mathrel{\vdots} 30$. Lấy hai số $a_5, a_6$ bất kì. Khi đó $a_5 + a_6 \mathrel{\vdots} 2$. Vậy $(a_1 - a_2)(a_3 - a_4)(a_5 + a_6) \mathrel{\vdots} 30 \cdot 30 \cdot 2 = 1800$.

Nếu $4$ số này khi chia cho $5$ có các số dư khác nhau là $\{1, 2, 3, 4\}$. Giả sử $a_5 \equiv 1 \pmod 5$, $a_6 \equiv 4 \pmod 5$. Khi đó $a_5 + a_6 \mathrel{\vdots} 5$. Với hai số còn lại $a_3$ và $a_4$ thì $a_3 - a_4 \mathrel{\vdots} 3$. Vì $a_5, a_6, a_3, a_4$ lẻ $\Rightarrow a_5 + a_6 \mathrel{\vdots} 10$, $a_3 - a_4 \mathrel{\vdots} 6$. Do đó:
$$(a_1 - a_2)(a_3 - a_4)(a_5 + a_6) \mathrel{\vdots} 30 \cdot 10 \cdot 6 = 1800.$$

**Nhận xét.** Lời giải của bạn Dương rất tốt, ngắn gọn chính xác. Ngoài ra cũng có nhiều bạn giải đúng nhưng lập luận còn đôi chỗ chưa rõ ràng hoặc lập luận dài dòng. Các bạn có lời giải đúng tiêu biểu: Đỗ Hải Ninh (Hà Nội), Đinh Thị Thêu (Thái Bình), Lê Vĩnh Thịnh, Bùi Ngọc Hân (Thanh Hóa), Lê Minh Châu, Trần Quang Ninh, Trần Quốc Việt (Nam Định), Võ Nhật Quỳ (Đắc Lắc), Hoàng Hồng Nam, Trần Trung Duy (Khánh Hòa), Phạm Đức Hiệp (Hải Phòng), Đào Duy Hào (Phú Thọ), Nguyễn Tiến Quang (Lào Cai), Nguyễn Khánh (Yên Bái), Trương Văn Hiệu (Quảng Nam)...

*ĐẶNG HÙNG THẮNG*

## Bài T2/252

**Đề bài.** Giải phương trình:
$$2(x^2 - 3x + 2) = 3\sqrt{x^3 + 8}.$$

**Lời giải** *(của Đặng Phương Thảo, $8\text{A}_2$, Lương Thế Vinh, Nam Định)*.

Điều kiện để phương trình có nghĩa:
$$x^2 - 3x + 2 \ge 0, \quad x^3 + 8 \ge 0 \quad \text{hay} \quad -2 \le x \le 1 \text{ và } x \ge 2.$$

Đặt $u = \sqrt{x^2 - 2x + 4}$, $v = \sqrt{x + 2}$ ($u > 0;\, v \ge 0$). Ta có:
$$\begin{aligned}
2(x^2 - 3x + 2) = 3\sqrt{x^3 + 8} &\iff 2(u^2 - v^2) = 3uv \\
&\iff (u - 2v)(2u + v) = 0 \\
&\iff u - 2v = 0 \quad (\text{vì } 2u + v > 0).
\end{aligned}$$

Vậy có:
$$\sqrt{x^2 - 2x + 4} - 2\sqrt{x + 2} = 0 \iff x^2 - 2x + 4 = 4x + 8 \iff x^2 - 6x - 4 = 0.$$

Giải phương trình này ta được $x_{1,2} = 3 \pm \sqrt{13}$.

Ta thấy $x_1 = 3 + \sqrt{13} > 2$ và $x_2 = 3 - \sqrt{13}$ thỏa mãn $-2 < x_2 < 0$. Vậy phương trình có hai nghiệm là $x_{1,2} = 3 \pm \sqrt{13}$.

**Nhận xét.**
1) Rất nhiều bạn quên điều kiện để phương trình có nghĩa.
2) Nhiều bạn ở khắp các tỉnh thành (Thái Nguyên, Bắc Ninh, Lào Cai, Yên Bái, Phú Thọ, Vĩnh Phúc, Hà Tây, Hà Nam, Hà Nội, Quảng Ninh, Hải Phòng, Hải Dương, Hưng Yên, Thái Bình, Thanh Hóa, Nghệ An, Hà Tĩnh, Quảng Bình, Quảng Trị, Thừa Thiên – Huế, Đà Nẵng, Quảng Ngãi, Bình Định, Khánh Hòa, Tây Ninh, Đồng Nai, TP. Hồ Chí Minh, Bà Rịa – Vũng Tàu...) đã gửi lời giải tốt.

*TỐ NGUYÊN*

## Bài T3/252

**Đề bài.** Xét các số $x, y, z > 1$ thỏa mãn điều kiện $x + y + z = xyz$. Hãy tìm giá trị nhỏ nhất của biểu thức:
$$P = \frac{y - 2}{x^2} + \frac{z - 2}{y^2} + \frac{x - 2}{z^2}.$$

**Lời giải** *(của bạn Nguyễn Đức Nhật, $8\text{A}_2$, THCS Nguyễn Trường Tộ, Hà Nội)*.

Từ giả thiết ta có:
$$\frac{1}{xy} + \frac{1}{yz} + \frac{1}{zx} = 1.$$

Ta có:
$$\begin{aligned}
P &= \frac{(x - 1) + (y - 1)}{x^2} + \frac{(y - 1) + (z - 1)}{y^2} + \frac{(z - 1) + (x - 1)}{z^2} - \left(\frac{1}{x} + \frac{1}{y} + \frac{1}{z}\right) \\
  &= (x - 1)\left[\frac{1}{x^2} + \frac{1}{z^2}\right] + (y - 1)\left[\frac{1}{x^2} + \frac{1}{y^2}\right] + (z - 1)\left[\frac{1}{y^2} + \frac{1}{z^2}\right] - \left(\frac{1}{x} + \frac{1}{y} + \frac{1}{z}\right) \\
  &\ge \frac{2(x - 1)}{xz} + \frac{2(y - 1)}{xy} + \frac{2(z - 1)}{yz} - \left(\frac{1}{x} + \frac{1}{y} + \frac{1}{z}\right) \\
  &= \frac{1}{x} + \frac{1}{y} + \frac{1}{z} - 2. \tag{1}
\end{aligned}$$

Mặt khác:
$$\left(\frac{1}{x} + \frac{1}{y} + \frac{1}{z}\right)^2 \ge 3\left(\frac{1}{xy} + \frac{1}{yz} + \frac{1}{zx}\right) = 3. \tag{2}$$

Từ $(1)$, $(2)$ suy ra $P \ge \sqrt{3} - 2$.

Đẳng thức xảy ra khi $x = y = z = \sqrt{3}$, nên $P$ nhỏ nhất là $\sqrt{3} - 2$.

**Nhận xét.**
1) Bạn Nhật còn đưa ra bài toán tổng quát và giải đúng bài đó.
2) Bạn Lê Minh Đức, 9A, THCS Lê Quý Đôn, Hải Dương nhận xét $(y - 1)\left(\dfrac{1}{x} - \dfrac{1}{y}\right)^2 \ge 0$ để có $\dfrac{y}{x^2} + \dfrac{1}{y} - \dfrac{2}{x} - \dfrac{1}{x^2} - \dfrac{1}{y^2} + \dfrac{2}{xy} \ge 0$ và thêm hai bất đẳng thức tương tự nữa, đã nhận được:
$$P \ge \left(\frac{1}{x} + \frac{1}{y} + \frac{1}{z}\right) - 2\left(\frac{1}{xy} + \frac{1}{yz} + \frac{1}{zx}\right).$$
Từ đó bạn Đức cũng có kết quả bài toán.
3) Một số bạn nhận xét là $x, y, z$ bình đẳng nên giả sử $x \ge y \ge z > 1$. Thực ra biểu thức $P$ rất phụ thuộc vào thứ tự của $x, y, z$. Có bạn nhận xét $P$ nhỏ nhất khi và chỉ khi từng số hạng $\dfrac{y-2}{x^2}, \dfrac{z-2}{y^2}, \dfrac{x-2}{z^2}$ nhỏ nhất và dẫn đến kết quả sai. Có bạn chứng minh $P \ge Q$ với $Q$ là biểu thức chứa $x, y, z$ rồi kết luận $P$ nhỏ nhất khi và chỉ khi đẳng thức xảy ra (?).
4) Các bạn có lời giải tốt: Vũ Đức Nghĩa (THCS Đông Cương, TP Thanh Hóa), Ngô Trung Hiếu ($9_1$, Trường Nguyễn Du, Q1, TP Hồ Chí Minh).

*LÊ THỐNG NHẤT*

## Bài T4/252

**Đề bài.** Cho tam giác $ABC$ với phân giác góc trong $AD$. Lấy điểm $E$ và $F$ nằm giữa $A, D$ sao cho $\angle ABE = \angle CBF$. Chứng minh rằng $\angle ACE = \angle BCF$.

**Lời giải.**

- **Nếu $E$ nằm giữa $A$ và $F$.**

**Cách 1.** Kéo dài $BE$ gặp đường tròn ngoại tiếp $\triangle AEC$ tại $I$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/256/figures/fig-05-t4-cach1.svg' | relative_url }}" alt="Hình vẽ Bài T4/252 — Cách 1">
  <figcaption>Hình vẽ minh họa Cách 1 bài T4/252</figcaption>
</figure>

Ta có $\angle EIC = \angle EAC = \angle EAB$ nên $\triangle ABE \sim \triangle IBC$.

Suy ra $\dfrac{BF}{BC} = \dfrac{BA}{BI}$ hay $\dfrac{BF}{BA} = \dfrac{BC}{BI}$ (với điểm $E$ thay vì $F$ ở vế đầu của phép đồng dạng $\triangle ABE \sim \triangle IBC$, suy ra $\dfrac{BE}{BC} = \dfrac{BA}{BI}$, và với góc $\angle ABE = \angle CBF$, ta xét $\triangle ABI \sim \triangle FBC$). Lại có $\angle ABE = \angle CBF$, nên $\triangle ABI \sim \triangle FBC$.

Vậy $\angle BCF = \angle ACE$.

**Cách 2.** Gọi $I, H$ lần lượt là điểm đối xứng của $E$ qua $AB$ và $AC$; $K$ là đối xứng của $F$ qua $BC$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/256/figures/fig-05-t4-cach2.svg' | relative_url }}" alt="Hình vẽ Bài T4/252 — Cách 2">
  <figcaption>Hình vẽ minh họa Cách 2 bài T4/252</figcaption>
</figure>

Ta có $\triangle AIH$ cân, $AD$ là phân giác nên $AD$ là trung trực của $IH$. Suy ra $FI = FH$ $(1)$.

$\triangle FBI = \triangle KBE$ nên $FI = KE$ $(2)$.

Từ $(1)$ và $(2)$ suy ra $KE = FH$. Nên $\triangle CEK = \triangle CHF$ (c.c.c). Suy ra $\angle HCF = \angle ECK$. Từ đó $\angle ACE = \angle BCF$.

**Cách 3.** Gọi $\angle ABE = \angle CBF = \alpha$, $\angle ACE = \beta$, $\angle BCF = \gamma$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/256/figures/fig-05-t4-cach3.svg' | relative_url }}" alt="Hình vẽ Bài T4/252 — Cách 3">
  <figcaption>Hình vẽ minh họa Cách 3 bài T4/252</figcaption>
</figure>

Ta có:
$$\frac{S_{\triangle ACE}}{S_{\triangle DCF}} = \frac{\dfrac{1}{2} AC \cdot CE \cdot \sin\beta}{\dfrac{1}{2} DC \cdot CF \cdot \sin\gamma}. \tag{1}$$

Mà:
$$\frac{S_{\triangle ACE}}{S_{\triangle DCF}} = \frac{S_{\triangle ABE}}{S_{\triangle DBF}} = \frac{\dfrac{1}{2} AB \cdot BE \cdot \sin\alpha}{\dfrac{1}{2} BD \cdot BF \cdot \sin\alpha}. \tag{2}$$

Từ $(1)$ và $(2)$ suy ra:
$$\frac{AC}{CD} \cdot \frac{CE}{CF} \cdot \frac{\sin\beta}{\sin\gamma} = \frac{AB}{BD} \cdot \frac{BE}{BF}.$$

Mặt khác $\dfrac{AC}{CD} = \dfrac{AB}{BD}$ và $\dfrac{CE}{CF} = \dfrac{BE}{BF}$ (do $E, F$ thuộc $AD$), nên $\dfrac{\sin\beta}{\sin\gamma} = 1$, tức $\angle ACE = \angle DCF$.

- **Trường hợp $F$ nằm giữa $A$ và $E$:** bạn đọc tự chứng minh.

**Nhận xét.**
1) Các bạn có thể xem lại bài toán T4/237 để từ hai bài toán này dẫn đến bài tổng quát hơn.
2) Bài này còn nhiều cách giải khác.
3) Nhiều bạn ở các tỉnh Lào Cai, Yên Bái, Thái Nguyên, Vĩnh Phúc, Hải Dương, Bắc Giang, Hà Tây, Hà Nội, Hải Phòng, Nam Định, Thanh Hóa, Nghệ An, Hà Tĩnh, Thừa Thiên – Huế, Quảng Nam, Quảng Ngãi, Khánh Hòa, Bạc Liêu đã gửi lời giải tốt.

*VŨ KIM THỦY*

## Bài T5/252

**Đề bài.** $M$ là một điểm nằm bên trong tam giác $ABC$. Đường thẳng $AM, BM, CM$ cắt $BC, CA, AB$ lần lượt tại $A_1, B_1, C_1$. Tìm vị trí của điểm $M$ sao cho biểu thức:
$$\frac{AM}{MA_1} \cdot \frac{BM}{MB_1} \cdot \frac{CM}{MC_1}$$
đạt giá trị bé nhất.

**Lời giải.** (Xem hình)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/256/figures/fig-05-t5-252.svg' | relative_url }}" alt="Hình vẽ Bài T5/252">
  <figcaption>Hình vẽ minh họa các cách giải bài T5/252</figcaption>
</figure>

**Cách 1.** Gọi $S_1, S_2, S_3$ lần lượt là diện tích các tam giác $ABM, ACM, BCM$. Chú ý rằng hai tam giác có cùng đường cao thì tỉ số diện tích của chúng bằng tỉ số hai cạnh đáy. Ta có:
$$\frac{AM}{MA_1} = \frac{S_{ABM}}{S_{BMA_1}} = \frac{S_{ACM}}{S_{CMA_1}} = \frac{S_{ABM} + S_{ACM}}{S_{BMA_1} + S_{CMA_1}} = \frac{S_1 + S_2}{S_3}.$$

Tương tự có:
$$\frac{BM}{MB_1} = \frac{S_1 + S_3}{S_2}, \qquad \frac{CM}{MC_1} = \frac{S_2 + S_3}{S_1}.$$

Từ đó áp dụng bất đẳng thức Côsi được:
$$\frac{AM}{MA_1} \cdot \frac{BM}{MB_1} \cdot \frac{CM}{MC_1} = \frac{S_1 + S_2}{S_3} \cdot \frac{S_1 + S_3}{S_2} \cdot \frac{S_2 + S_3}{S_1} \ge \frac{2\sqrt{S_1 S_2} \cdot 2\sqrt{S_1 S_3} \cdot 2\sqrt{S_2 S_3}}{S_3 \cdot S_2 \cdot S_1} = 8.$$

Dấu bằng xảy ra khi $S_1 = S_2 = S_3 = \dfrac{1}{3} S_{ABC} \Rightarrow \dfrac{AM}{MA_1} = 2 = \dfrac{BM}{MB_1}$, lúc đó $M$ là trọng tâm $\triangle ABC$.

**Cách 2** *(của bạn Kim Đình Thái, THCS Yên Lạc, Vĩnh Phúc)*.

Qua $M$ kẻ $MD \parallel AB$ và cắt $BC$ tại $D$. Qua $M$ kẻ $ME \parallel AC$ và cắt $BC$ tại $E$. Áp dụng định lí Talet có:
$$\frac{AM}{MA_1} = \frac{BD}{DA_1} = \frac{EC}{EA_1} = \frac{BD + EC}{DA_1 + EA_1} = \frac{BD + EC}{DE}.$$

Mặt khác:
$$\frac{BM}{MB_1} = \frac{BE}{EC} = \frac{BD + DE}{EC}, \qquad \frac{CM}{MC_1} = \frac{DC}{BD} = \frac{DE + EC}{BD}.$$

Từ đó áp dụng bất đẳng thức Côsi được:
$$\frac{AM}{MA_1} \cdot \frac{BM}{MB_1} \cdot \frac{CM}{MC_1} = \frac{BD + EC}{DE} \cdot \frac{BD + DE}{EC} \cdot \frac{DE + EC}{BD} \ge \frac{2\sqrt{BD \cdot EC} \cdot 2\sqrt{BD \cdot DE} \cdot 2\sqrt{DE \cdot EC}}{DE \cdot EC \cdot BD} = 8.$$

Dấu bằng xảy ra khi $BD = DE = EC \Rightarrow MC = 2MC_1$ và $MB = 2MB_1$, lúc đó $M$ là trọng tâm $\triangle ABC$.

**Cách 3.** Qua $A$ kẻ đường thẳng $\Delta \parallel BC$. Các tia $BM$ và $CM$ cắt $\Delta$ lần lượt tại $Q$ và $P$. Áp dụng định lí Talet có:
$$\frac{AM}{MA_1} = \frac{PA}{CA_1} = \frac{AQ}{BA_1} = \frac{PA + AQ}{CA_1 + BA_1} = \frac{PA + AQ}{BC} = \frac{PA}{BC} + \frac{AQ}{BC} = \frac{AC_1}{BC_1} + \frac{AB_1}{CB_1}.$$

Tương tự có:
$$\frac{BM}{MB_1} = \frac{BC_1}{AC_1} + \frac{BA_1}{CA_1}, \qquad \frac{CM}{MC_1} = \frac{CA_1}{BA_1} + \frac{CB_1}{AB_1}.$$

Từ đó áp dụng bất đẳng thức Côsi được:
$$\frac{AM}{MA_1} \cdot \frac{BM}{MB_1} \cdot \frac{CM}{MC_1} \ge 2\sqrt{\frac{AC_1 \cdot AB_1}{BC_1 \cdot CB_1}} \cdot 2\sqrt{\frac{BC_1 \cdot BA_1}{AC_1 \cdot CA_1}} \cdot 2\sqrt{\frac{CA_1 \cdot CB_1}{BA_1 \cdot AB_1}} = 8.$$

Dấu bằng xảy ra khi $\dfrac{AC_1}{BC_1} = \dfrac{AB_1}{CB_1}$, $\dfrac{BC_1}{AC_1} = \dfrac{BA_1}{CA_1}$, $\dfrac{CA_1}{BA_1} = \dfrac{CB_1}{AB_1}$, suy ra $AC_1 = BC_1$, $AB_1 = CB_1$, $BA_1 = CA_1$, tức $M$ là trọng tâm $\triangle ABC$.

**Nhận xét.**
1) Trong 399 bài gửi tới tòa soạn có 380 bài giải tốt. Hầu hết các bạn đều giải theo cách 1. Cần lưu ý rằng khi đề bài đòi hỏi xét tỉ số các đoạn thẳng thì ngoài hướng chuyển về xét tỉ số diện tích các tam giác, nên tìm cách kẻ đường thẳng song song để áp dụng được định lí Talet (cách 2 và cách 3). Ngoài ra còn có thể đặt $\dfrac{AA_1}{MA_1} = x$, $\dfrac{BB_1}{MB_1} = y$, $\dfrac{CC_1}{MC_1} = z$ với $\dfrac{1}{x} + \dfrac{1}{y} + \dfrac{1}{z} = 1$ và biến đổi:
$$\frac{AM}{MA_1} \cdot \frac{BM}{MB_1} \cdot \frac{CM}{MC_1} = (x - 1)(y - 1)(z - 1) = x + y + z - 1 = (x + y + z)\left(\frac{1}{x} + \frac{1}{y} + \frac{1}{z}\right) - 1 \ge 9 - 1 = 8.$$
2) Các bạn đã giải bài này bằng 2 hoặc 3 cách: Nguyễn Đức Nhật (Hà Nội), Nguyễn Minh Khang (Vĩnh Phúc), Lê Lương Hùng (Hà Nam), Đỗ Ngọc Kiên (Hải Phòng), Khương Thu Phương, Nguyễn Ngọc Hoan (Thanh Hóa), Vũ Trung Thu (Quảng Ngãi).
3) Nhiều bạn trên cả nước (Hà Nội, Lào Cai, Yên Bái, Vĩnh Phúc, Hà Tây, Bắc Giang, Hải Dương, Nam Định, Hải Phòng, Thanh Hóa, Nghệ An, Quảng Ngãi, Quảng Nam, Quảng Trị, Khánh Hòa, Đắc Lắc, Bạc Liêu, Cà Mau) có lời giải đầy đủ và gọn.

*VIỆT HẢI*

## Bài T6/252

**Đề bài.** Tìm tất cả các số nguyên dương $x, y, z$ thỏa mãn $x^2 + y^2 = z^2$ biết rằng $z$ là một số tự nhiên lẻ và $x, y$ là lũy thừa của một số nguyên tố.

**Lời giải** *(của bạn Trần Bá Đôn, 11CT ĐHKHTN Huế, Thừa Thiên – Huế)*.

Vì $z$ lẻ suy ra $x$ và $y$ khác tính chẵn lẻ. Không giảm tổng quát giả sử $x$ chẵn, $y$ lẻ. Theo giả thiết $x = 2^k$, $y = p^t$ ($p$ lẻ, nguyên tố).

Ta có $x^2 = 2^{2k} = (z - y)(z + y)$. Vậy:
$$\begin{cases} z - y = 2^u \\ z + y = 2^v \\ u + v = 2k,\; u < v. \end{cases}$$

Suy ra $y = 2^{v-1} - 2^{u-1}$.

Vì $y$ lẻ nên $u = 1$ và $y = 2^{2k-2} - 1 = (2^{k-1} - 1)(2^{k-1} + 1) = p^t$.

Nếu $2^{k-1} - 1 > 1$ thì $2^{k-1} - 1 \mathrel{\vdots} p$ và $2^{k-1} + 1 \mathrel{\vdots} p \Rightarrow 2 \mathrel{\vdots} p$, mâu thuẫn.

Thành thử $2^{k-1} - 1 = 1 \Rightarrow k = 2 \Rightarrow x = 4$, $y = 3$ và $z = 5$.

Vậy ta có nghiệm $(3, 4, 5)$ và $(4, 3, 5)$.

**Nhận xét.**
1) Giả thiết $z$ lẻ thực ra là không cần thiết. Thật ra $x, y$ không thể cùng lẻ vì nếu thế $z^2 \equiv 2 \pmod 4$, không xảy ra. Giả sử $x, y$ chẵn, $x = 2^a$, $y = 2^b$. Dễ thấy $x \ne y$ nên ta giả thiết $x > y \iff a > b$. Khi đó $x^2 + y^2 = z^2 \Rightarrow 2^{2a} + 2^{2b} = z^2 \Rightarrow 2^{2b}(2^{2(a-b)} + 1) = z^2$. Giả sử $z = 2^c m$ với $m$ lẻ $\Rightarrow 2^{2b}(2^{2(a-b)} + 1) = 2^{2c} m^2 \iff \begin{cases} b = c \\ 2^{2(a-b)} + 1 = m^2. \end{cases}$ Đặt $a - b = t > 0 \Rightarrow 2^{2t} = m^2 - 1 = (m - 1)(m + 1) \Rightarrow \begin{cases} m + 1 = 2^\alpha \\ m - 1 = 2^\beta \\ \alpha > \beta \end{cases} \Rightarrow 2 = 2^\beta(2^{\alpha - \beta} - 1) \Rightarrow \beta = 1 \Rightarrow m = 3 \Rightarrow 2^{2t} = 8$, mâu thuẫn. Như vậy $x, y$ cùng chẵn cũng không xảy ra.
2) Phương trình $x^2 + y^2 = z^2$ với $x, y$ nguyên tố cùng nhau có nghiệm là:
$$\begin{cases} x = 2mn \\ y = m^2 - n^2 \\ z = m^2 + n^2 \end{cases} \quad \text{hoặc} \quad \begin{cases} x = m^2 - n^2 \\ y = 2mn \\ z = m^2 + n^2 \end{cases}$$
trong đó $m, n$ là hai số nguyên tố cùng nhau bất kì. Các bạn có thể xem chứng minh kết quả này trong cuốn *"Bài giảng số học"*, NXB Giáo dục 1996.
3) Bài này được rất nhiều bạn tham gia giải, hoan nghênh nhiều bạn ở THCS đã tham gia giải bài toán này. Các bạn có lời giải tốt tiêu biểu: Nguyễn Thanh Hảo (Hải Dương), Đặng Thị Thanh Huyền, Đặng Hoàng Minh Hiếu (Thái Bình), Phạm Quang Huy, Đào Hải Long (Hà Nội), Lương Thế Nhân (Bạc Liêu), Đỗ Trường Giang, Trần Thu Hương (Vĩnh Phúc), Trần Quốc Việt (Nam Định), Nguyễn Văn Bình (Quảng Bình), Hà Minh Ngọc (Đồng Nai), Trần Tuấn Anh, Võ Duy (Khánh Hòa), Trần Tất Đạt, Trần Văn Hà (Hải Phòng), Nguyễn Như Thắng (Hà Bắc), Lưu Ngọc Tuấn (Thanh Hóa).

*ĐẶNG HÙNG THẮNG*

## Bài T7/252

**Đề bài.** Cho số thực $\alpha > 2$. Cho dãy số thực dương $\{a_n\}_{n=1}^\infty$ thỏa mãn điều kiện:
$$a_n^\alpha = a_1 + a_2 + \dots + a_{n-1} \quad \text{với mọi } n \ge 2.$$
Chứng minh rằng dãy $\left\{\dfrac{a_n}{n}\right\}_{n=1}^\infty$ có giới hạn hữu hạn khi $n \to \infty$ và hãy tìm giới hạn đó.

**Lời giải.**

**Cách 1** *(của đa số các bạn)*.

Ta có:
$$a_{n+1}^\alpha = a_1 + a_2 + \dots + a_n = a_n^\alpha + a_n > a_n^\alpha,$$
hay $a_2 < a_3 < a_4 < \dots$

Suy ra:
$$a_n^\alpha + a_n = a_{n+1}^\alpha = a_1 + a_2 + \dots + a_n < a_1 + (n - 1)a_n,$$
hay:
$$a_n^\alpha < a_1 + (n - 2)a_n. \tag{*}$$

- Nếu $a_1 < 1$ thì $a_2^\alpha = a_1 < 1 \Rightarrow a_2 > a_1 \Rightarrow a_n > a_1$. Từ $(*)$ suy ra:
$$a_n^\alpha < a_n + (n - 2)a_n = (n - 1)a_n \Rightarrow a_n^{\alpha - 1} < n - 1 \Rightarrow 0 < \left(\frac{a_n}{n}\right)^{\alpha - 1} < \frac{n - 1}{n^{\alpha - 1}} = \frac{1 - \frac{1}{n}}{n^{\alpha - 2}}.$$
Vì $\lim\limits_{n \to \infty} \dfrac{1 - \frac{1}{n}}{n^{\alpha - 2}} = 0$ nên $\lim\limits_{n \to \infty} \left(\dfrac{a_n}{n}\right)^{\alpha - 1} = 0 \Rightarrow \lim\limits_{n \to \infty} \dfrac{a_n}{n} = 0$.

- Nếu $a_1 \ge 1$ thì $a_n > 1$ với mọi $n \ge 2$. Từ $(*)$ suy ra:
$$0 < \left(\frac{a_n}{n}\right)^{\alpha - 1} < \frac{a_1}{n^{\alpha - 1} \cdot a_n} + \frac{n - 2}{n^{\alpha - 1}} < \frac{a_1}{n^{\alpha - 1}} + \frac{n - 2}{n^{\alpha - 1}}.$$
Vì $\lim\limits_{n \to \infty} \left(\dfrac{a_1}{n^{\alpha - 1}} + \dfrac{n - 2}{n^{\alpha - 1}}\right) = 0$ nên $\lim\limits_{n \to \infty} \left(\dfrac{a_n}{n}\right)^{\alpha - 1} = 0$.

**Cách 2.** Từ kết luận $a_2 < a_3 < a_4 < \dots$, ta có:
$$a_{n+1}^\alpha = a_n^\alpha + a_n = a_n\bigl(a_n^{\alpha - 1} + 1\bigr) < a_{n+1}\bigl(a_n^{\alpha - 1} + 1\bigr),$$
hay $a_{n+1}^{\alpha - 1} < a_n^{\alpha - 1} + 1$ với $n = 2, 3, \dots$

Suy ra (theo quy nạp):
$$a_{n+1}^{\alpha - 1} < a_2^{\alpha - 1} + n - 1 \quad \text{hay} \quad 0 < \left(\frac{a_{n+1}}{n + 1}\right)^{\alpha - 1} < \left(\frac{a_2}{n + 1}\right)^{\alpha - 1} + \frac{n - 1}{(n + 1)^{\alpha - 1}}.$$

Do $\lim\limits_{n \to \infty} \left(\dfrac{a_2}{n + 1}\right)^{\alpha - 1} = 0$ và $\lim\limits_{n \to \infty} \dfrac{n - 1}{(n + 1)^{\alpha - 1}} = 0$ nên $\lim\limits_{n \to \infty} \left(\dfrac{a_{n+1}}{n + 1}\right)^{\alpha - 1} = 0$.

Vậy $\lim\limits_{n \to \infty} \dfrac{a_n}{n} = 0$.

**Nhận xét.** Các bạn sau đây có lời giải tốt: Dương Quang Huy (Yên Bái), Nguyễn Trung Lập, Nguyễn Duy Tân, Phạm Hoàng Hà (Vĩnh Phúc), Bùi Thu Thái, Nguyễn Dũng, Đào Thu Mai (Hải Dương), Nguyễn Trọng Kiên (Nam Định), Hoàng Ngọc Dương (Thanh Hóa), Trần Bá Đôn (Huế), Trương Hoàng Phương, Lê Huyền Đức (Bà Rịa – Vũng Tàu).

*NGUYỄN VĂN MẬU*

## Bài T8/252

**Đề bài.** Điền $29$ số nguyên dương đầu tiên vào các ô vuông con của bảng $6 \times 5$ như sau (*Bảng 1*):

| 1 | 2 | 3 | 4 | 5 |
| :-: | :-: | :-: | :-: | :-: |
| 6 | 7 | 8 | 9 | 10 |
| 11 | 12 | | 13 | 14 |
| 15 | 16 | 17 | 18 | 19 |
| 20 | 21 | 22 | 23 | 24 |
| 25 | 26 | 27 | 28 | 29 |

Cho phép thay đổi vị trí của các số trong bảng theo quy tắc: Mỗi lần, lấy một số nằm ở ô kề với ô trống rồi chuyển số đó sang ô trống.

Hỏi nhờ việc thực hiện liên tiếp một số hữu hạn lần phép chuyển số nói trên đối với bảng số ban đầu ta có thể nhận được bảng số sau (*Bảng 2*) hay không?

| 29 | 2 | 3 | 4 | 5 |
| :-: | :-: | :-: | :-: | :-: |
| 6 | 7 | 8 | 9 | 10 |
| 11 | 12 | | 13 | 14 |
| 15 | 16 | 17 | 18 | 19 |
| 20 | 21 | 22 | 23 | 24 |
| 25 | 26 | 27 | 28 | 1 |

**Lời giải.** Giả sử, nhờ phép chuyển số theo quy tắc của đề bài, từ Bảng 1 ta có thể nhận được Bảng 2. $(*)$

Ta coi ô trống của mỗi bảng là ô được điền số $0$. Với mỗi bảng số nhận được trong quá trình chuyển số, ta liệt kê tất cả các số trong bảng theo thứ tự từ trái qua phải, từ trên xuống dưới. Khi đó, ứng với mỗi bảng số ta sẽ có một hoán vị của $30$ số tự nhiên đầu tiên. Và do đó, giả sử $(*)$ cho thấy: từ hoán vị $(1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 0, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29)$ (gọi là hoán vị I) ta có thể nhận được hoán vị $(29, 2, 3, 4, \dots, 11, 12, 0, 13, 14, 15, \dots, 27, 28, 1)$ (gọi là hoán vị II) nhờ việc thực hiện liên tiếp một số hữu hạn lần phép đổi chỗ các số hạng trong hoán vị theo quy tắc: mỗi lần, lấy một số hạng khác $0$ của hoán vị rồi đổi vị trí của số hạng đó và $0$ cho nhau $(1)$.

Giả sử $(a_1, a_2, \dots, a_{30})$ là một hoán vị của $30$ số tự nhiên đầu tiên. Ta gọi cặp số $(a_i, a_j)$ là cặp số ngược của hoán vị vừa nêu nếu $a_i > a_j$ và $i < j$. Dễ thấy, sau một lần thực hiện phép đổi chỗ các số hạng theo quy tắc $(1)$ đối với hoán vị $(a_1, a_2, \dots, a_{30})$ thì số cặp số ngược của hoán vị đó sẽ tăng hoặc giảm một số lẻ đơn vị $(2)$.

Ta có: số cặp số ngược của hoán vị I là $12$ và số cặp số ngược của hoán vị II là $67$. Từ đó, kết hợp với $(2)$, suy ra từ hoán vị I ta chỉ có thể nhận được hoán vị II sau một số lẻ lần thực hiện phép đổi chỗ các số hạng. Điều này cho thấy, nếu từ Bảng 1 ta nhận được Bảng 2 thì số lần chuyển số phải là số lẻ $(3)$.

Tô màu tất cả các ô vuông con của bảng $6 \times 5$ bởi hai màu xanh, đỏ sao cho hai ô kề nhau có màu khác nhau. Thế thì, sau mỗi lần chuyển số, số $0$ sẽ được chuyển từ ô có màu này sang ô có màu kia. Và vì thế, do số $0$ ở Bảng 1 và số $0$ ở Bảng 2 nằm ở hai ô cùng màu nên từ Bảng 1 ta chỉ có thể nhận được Bảng 2 sau một số chẵn lần chuyển số. Điều này mâu thuẫn với $(3)$ và mâu thuẫn đó cho thấy: Từ Bảng 1 ta không thể nhận được Bảng 2 nhờ phép chuyển số theo quy tắc của đề bài.

**Nhận xét.** Tòa soạn đã nhận được lời giải của $9$ bạn gửi tới. Trong số đó có $3$ bạn cho rằng câu trả lời cho bài toán là "Có thể". Trong $6$ bạn có câu trả lời cho bài toán là "Không thể" chỉ có $3$ bạn cho lời giải đúng. Đó là các bạn: Nguyễn Trọng Kiên (10CT, THPT Lê Hồng Phong, Nam Định), Nguyễn Trung Lập ($11\text{A}_1$, trường chuyên Vĩnh Phúc) và Hoàng Tùng (10 Toán, khối PTCT-Tin, ĐHKHTN-ĐHQG, Hà Nội).

*NGUYỄN KHẮC MINH*

## Bài T9/252

**Đề bài.** Gọi $H_i, D_i, M_i$ lần lượt là chân các đường cao, phân giác, trung tuyến hạ từ đỉnh $A_i$ của tam giác $A_1 A_2 A_3$ ($i = 1, 2, 3$). Tồn tại hay không một tam giác $A_1 A_2 A_3$ có độ dài các cạnh đôi một khác nhau sao cho:
$$D_i H_i = D_i M_i \quad (i = 1, 2, 3).$$

**Lời giải.**

**Cách 1** *(của Đỗ Trung Kiên, $12\text{A}_1$, PTTH chuyên Vĩnh Phúc)*.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/256/figures/fig-05-t9-cach1.svg' | relative_url }}" alt="Hình vẽ Bài T9/252 — Cách 1">
  <figcaption>Hình vẽ minh họa Cách 1 bài T9/252</figcaption>
</figure>

Giả sử tồn tại tam giác $A_1 A_2 A_3$ thỏa mãn điều kiện đề bài. Gọi $(O)$ là đường tròn ngoại tiếp tam giác. Đặt $A_2 A_3 = a$, $A_3 A_1 = b$, $A_1 A_2 = c$. Vì $A_1 A_2 A_3$ có độ dài các cạnh đôi một khác nhau nên các điểm $H_i, D_i, M_i$ đôi một phân biệt ($i = 1, 2, 3$).

Dễ thấy $D_i$ thuộc đoạn $H_i M_i$ ($i = 1, 2, 3$). Vì $D_1 H_1 = D_1 M_1$ nên $\triangle A_1 H_1 D_1 = \triangle B_1 M_1 D_1$ ($B_1$ là giao điểm của $OM_1$ và $(O)$ như hình vẽ) $\Rightarrow A_1 D_1 = B_1 D_1 \Rightarrow A_1 D_1^2 = B_1 D_1 \cdot A_1 D_1 \Rightarrow A_1 D_1^2 = A_2 D_1 \cdot A_3 D_1$ (hệ thức lượng trong đường tròn).

Vì $A_1 D_1$ là phân giác của góc $\angle A_2 A_1 A_3$ nên:
$$A_1 D_1^2 = \frac{bc}{(b + c)^2}(a + b + c)(-a + b + c); \qquad A_2 D_1 = \frac{ac}{b + c}; \qquad A_3 D_1 = \frac{ab}{b + c}.$$

Từ đó suy ra:
$$\frac{bc}{(b + c)^2}(a + b + c)(-a + b + c) = \frac{a^2 bc}{(b + c)^2}$$
$$\Rightarrow (a + b + c)(-a + b + c) = a^2 \Rightarrow (b + c)^2 - a^2 = a^2 \Rightarrow (b + c)^2 = 2a^2 \Rightarrow b + c = \sqrt{2}\,a. \tag{1}$$

Tương tự như vậy ta có:
$$c + a = \sqrt{2}\,b, \tag{2}$$
$$a + b = \sqrt{2}\,c. \tag{3}$$

Từ $(1), (2), (3)$ suy ra $2(a + b + c) = \sqrt{2}(a + b + c) \Rightarrow \sqrt{2} = 1$, mâu thuẫn!

Vậy không tồn tại tam giác $A_1 A_2 A_3$ thỏa mãn điều kiện đề bài.

**Cách 2** *(Nguyễn Trung Lập, $11\text{A}_1$, PTTH chuyên Vĩnh Phúc)*.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/256/figures/fig-05-t9-cach2.svg' | relative_url }}" alt="Hình vẽ Bài T9/252 — Cách 2">
  <figcaption>Hình vẽ minh họa Cách 2 bài T9/252</figcaption>
</figure>

Giả sử tồn tại tam giác $A_1 A_2 A_3$ thỏa mãn điều kiện đề bài. Trong tam giác $A_1 A_2 A_3$ có không ít hơn hai góc nhọn. Giả sử $A_2, A_3 < 90^\circ$.

Đặt $a_2 = A_1 A_3$, $a_3 = A_1 A_2$. Vì $A_1 D_1$ là phân giác nên:
$$\overrightarrow{A_1 D_1} = \frac{a_2}{a_2 + a_3}\overrightarrow{A_1 A_2} + \frac{a_3}{a_2 + a_3}\overrightarrow{A_1 A_3}. \tag{1}$$

Vì $A_1 D_1$ là trung tuyến của tam giác $A_1 H_1 M_1$ nên $\overrightarrow{A_1 D_1} = \dfrac{1}{2}\overrightarrow{A_1 H_1} + \dfrac{1}{2}\overrightarrow{A_1 M_1}$.

Lại có:
$$\overrightarrow{A_1 H_1} = \frac{\tan A_2}{\tan A_2 + \tan A_3}\overrightarrow{A_1 A_2} + \frac{\tan A_3}{\tan A_2 + \tan A_3}\overrightarrow{A_1 A_3}, \qquad \overrightarrow{A_1 M_1} = \frac{1}{2}\overrightarrow{A_1 A_2} + \frac{1}{2}\overrightarrow{A_1 A_3}.$$

Suy ra:
$$\overrightarrow{A_1 D_1} = \frac{1}{2}\left(\frac{\tan A_2}{\tan A_2 + \tan A_3} + \frac{1}{2}\right)\overrightarrow{A_1 A_2} + \frac{1}{2}\left(\frac{\tan A_3}{\tan A_2 + \tan A_3} + \frac{1}{2}\right)\overrightarrow{A_1 A_3}. \tag{2}$$

Từ $(1)$ và $(2)$ suy ra:
$$\frac{a_2}{a_2 + a_3} = \frac{1}{2}\left(\frac{\tan A_2}{\tan A_2 + \tan A_3} + \frac{1}{2}\right) \Rightarrow \frac{2a_2}{a_2 + a_3} = \frac{\tan A_2}{\tan A_2 + \tan A_3} + \frac{1}{2}$$
$$\Rightarrow \frac{a_2 - a_3}{a_2 + a_3} = \frac{\tan A_2 - \tan A_3}{2(\tan A_2 + \tan A_3)}$$
*(trừ $1$ vào hai vế; lưu ý trong bản in gốc viết $\dfrac{\tan A_3 - \tan A_2}{2(\tan A_2 + \tan A_3)}$ nên xét dấu đối ngược với $a_2 - a_3$)*: thực chất theo đúng hệ số từ $\overrightarrow{A_1 H_1} = \dfrac{\tan A_3}{\tan A_2 + \tan A_3}\overrightarrow{A_1 A_2} + \dfrac{\tan A_2}{\tan A_2 + \tan A_3}\overrightarrow{A_1 A_3}$ ta thu được:
$$\frac{a_2 - a_3}{a_2 + a_3} = \frac{\tan A_3 - \tan A_2}{2(\tan A_2 + \tan A_3)},$$
suy ra $a_2 - a_3$ và $\tan A_3 - \tan A_2$ cùng dấu.
- Nếu $A_2 > A_3 \Rightarrow \begin{cases} a_2 - a_3 > 0 \\ \tan A_3 - \tan A_2 < 0 \end{cases}$: Mâu thuẫn.
- Nếu $A_2 < A_3 \Rightarrow \begin{cases} a_2 - a_3 < 0 \\ \tan A_3 - \tan A_2 > 0 \end{cases}$: Mâu thuẫn.

Tóm lại: không tồn tại tam giác $A_1 A_2 A_3$ thỏa mãn điều kiện đề bài.

**Nhận xét.**
1) Có $4$ bạn giải sai, tuy nhiên số bạn giải hoàn toàn chính xác không nhiều.
2) Khi giải một bài toán hình học nếu lời giải phụ thuộc vào hình vẽ thì phải vẽ hết các thế hình có thể và tiến hành chứng minh trong từng trường hợp một.
3) Trong đề bài cần phải có giả thiết các cạnh tam giác $A_1 A_2 A_3$ đôi một khác nhau. Bạn Nguyễn Như Thắng, 9A, THCS Thuận Thành, Bắc Ninh đã chỉ ra một tam giác không đều mà có tính chất $D_i H_i = D_i M_i$ ($i = 1, 2, 3$). Đó là tam giác $A_1 A_2 A_3$ thỏa mãn $A_1 A_3 = A_2 A_3 = x$, $A_1 A_2 = (\sqrt{2} - 1)x$.
4) Các bạn có lời giải tốt: Triệu Tuấn Đạt, Vũ Ngọc Minh, Nguyễn Chiến Thắng (Hải Phòng), Trần Tất Đạt (Hà Nội), Trần Tuấn Anh (Khánh Hòa), Đinh Trung Hiếu (Thừa Thiên – Huế), Dương Quang Huy (Yên Bái).

*NGUYỄN MINH HÀ*

## Bài T10/252

**Đề bài.** Cho tứ diện $ABCD$ và điểm $M$ thỏa mãn điều kiện:
$$\alpha\overrightarrow{MA} + \beta\overrightarrow{MB} + \gamma\overrightarrow{MC} + \delta\overrightarrow{MD} = \vec{0}.$$
$\Delta$ là đường thẳng bất kì qua $M$, theo thứ tự cắt các mặt phẳng $(BCD), (CDA), (DAB), (ABC)$ tại $A_1, B_1, C_1, D_1$. Chứng minh rằng:
$$\frac{\alpha}{\overline{MA_1}} + \frac{\beta}{\overline{MB_1}} + \frac{\gamma}{\overline{MC_1}} + \frac{\delta}{\overline{MD_1}} = 0. \tag{*}$$

**Lời giải** *(của tác giả)*.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/256/figures/fig-05-t10-252.svg' | relative_url }}" alt="Hình vẽ Bài T10/252">
  <figcaption>Hình vẽ minh họa bài T10/252</figcaption>
</figure>

Nếu $\alpha = \beta = \gamma = \delta = 0$ thì $(*)$ đúng một cách tầm thường. Nếu $\alpha, \beta, \gamma, \delta$ không đồng thời bằng $0$ thì từ giả thiết $\alpha\overrightarrow{MA} + \beta\overrightarrow{MB} + \gamma\overrightarrow{MC} + \delta\overrightarrow{MD} = \vec{0}$ dễ dàng suy ra $\alpha + \beta + \gamma + \delta \ne 0$. Không mất tính tổng quát giả sử $\alpha + \beta + \gamma + \delta = 1$.

Xét hệ tọa độ $Axyz$ (với các trục theo các tia $AB, AC, AD$). Ta thấy trong hệ tọa độ này các mặt phẳng $(ACD), (ADB), (ABC), (BCD)$ lần lượt có phương trình là: $x = 0$; $y = 0$; $z = 0$; $x + y + z = 1$.

Vì $\alpha\overrightarrow{MA} + \beta\overrightarrow{MB} + \gamma\overrightarrow{MC} + \delta\overrightarrow{MD} = \vec{0} \Rightarrow \overrightarrow{AM} = \beta\overrightarrow{AB} + \gamma\overrightarrow{AC} + \delta\overrightarrow{AD} \Rightarrow M = (\beta, \gamma, \delta)$.

Giả sử $\Delta$ có vectơ chỉ phương $\vec{u} = (a, b, c)$. Vì $\Delta$ cắt tất cả các mặt phẳng $(ACD)$, $(ADB)$, $(ABC)$, $(BCD)$ nên dễ thấy $a \ne 0$; $b \ne 0$; $c \ne 0$; $a + b + c \ne 0$. Đường thẳng $\Delta$ có phương trình tham số:
$$\Delta : \begin{cases} x = \beta + ta \\ y = \gamma + tb \\ z = \delta + tc. \end{cases}$$

Từ đó suy ra:
$$\begin{cases}
A_1 = \left(\beta + \dfrac{\alpha a}{a+b+c},\; \gamma + \dfrac{\alpha b}{a+b+c},\; \delta + \dfrac{\alpha c}{a+b+c}\right) \\
B_1 = \left(0,\; \gamma - \dfrac{\beta b}{a},\; \delta - \dfrac{\beta c}{a}\right) \\
C_1 = \left(\beta - \dfrac{\gamma a}{b},\; 0,\; \delta - \dfrac{\gamma c}{b}\right) \\
D_1 = \left(\beta - \dfrac{\delta a}{c},\; \gamma - \dfrac{\delta b}{c},\; 0\right).
\end{cases}$$

Suy ra:
$$\begin{cases}
\overrightarrow{MA_1} = \left(\dfrac{\alpha a}{a+b+c},\; \dfrac{\alpha b}{a+b+c},\; \dfrac{\alpha c}{a+b+c}\right) \\
\overrightarrow{MB_1} = \left(-\beta,\; -\dfrac{\beta b}{a},\; -\dfrac{\beta c}{a}\right) \\
\overrightarrow{MC_1} = \left(-\dfrac{\gamma a}{b},\; -\gamma,\; -\dfrac{\gamma c}{b}\right) \\
\overrightarrow{MD_1} = \left(-\dfrac{\delta a}{c},\; -\dfrac{\delta b}{c},\; -\delta\right).
\end{cases}$$

Qua $M, A_1, B_1, C_1, D_1$ lần lượt dựng các mặt phẳng song song với $(ACD)$ cắt $AB$ tại các điểm tương ứng $M', A'_1, B'_1, C'_1, D'_1$. Theo định lí Talét tồn tại số $k \ne 0$ sao cho:
$$\begin{cases}
\overline{MA_1} = k\,\overline{M'A'_1} = k\dfrac{\alpha a}{a+b+c} \\
\overline{MB_1} = k\,\overline{M'B'_1} = k(-\beta) \\
\overline{MC_1} = k\,\overline{M'C'_1} = k\left(-\dfrac{\gamma a}{b}\right) \\
\overline{MD_1} = k\,\overline{M'D'_1} = k\left(-\dfrac{\delta a}{c}\right).
\end{cases}$$

Vậy:
$$\begin{aligned}
\frac{\alpha}{\overline{MA_1}} + \frac{\beta}{\overline{MB_1}} + \frac{\gamma}{\overline{MC_1}} + \frac{\delta}{\overline{MD_1}}
&= \frac{1}{k}\left(\frac{\alpha}{\dfrac{\alpha a}{a+b+c}} + \frac{\beta}{-\beta} + \frac{\gamma}{-\dfrac{\gamma a}{b}} + \frac{\delta}{-\dfrac{\delta a}{c}}\right) \\
&= \frac{1}{k}\left(1 + \frac{b}{a} + \frac{c}{a} - 1 - \frac{b}{a} - \frac{c}{a}\right) = 0 \quad (\text{đpcm}).
\end{aligned}$$

**Nhận xét.**
1) Vì không sử dụng phương pháp tọa độ trong không gian nên nhiều bạn giải dài và thiếu sáng sủa. Có bạn phải sử dụng khái niệm tích ngoài của ba vectơ trong không gian. Có bạn chỉ giải được bài toán trong trường hợp $M$ nằm trong tứ diện $ABCD$ thông qua khái niệm thể tích.
2) Các bạn có lời giải tốt: Vũ Thái Hòa (Hà Nội), Đặng Minh Hiển (Thái Bình), Lương Anh Hùng (Bà Rịa – Vũng Tàu), Đoàn Phương (Nam Định), Nguyễn Duy Tân (Vĩnh Phúc).
3) Bạn Đoàn Phương còn đưa ra nhận xét đúng sau: *Các trung điểm của các đoạn $AA_1, BB_1, CC_1, DD_1$ nằm trên một mặt phẳng.* Nhận xét này có thể chứng minh khá dễ dàng bằng phương pháp tọa độ trong không gian như trên.

*NGUYỄN MINH HÀ*

## Bài L1/252

**Đề bài.** Một hệ cấu tạo từ một đĩa đồng tính nằm ngang $A$, có khối lượng $m$, bán kính $R$ và một thanh mỏng $OB$ có hệ số xoắn $k$. Tìm biên độ dao động xoắn bé và năng lượng dao động, nếu tại thời điểm ban đầu người ta quay lệch đĩa một góc $\varphi_0$ khỏi vị trí cân bằng và truyền cho nó một vận tốc góc $\varphi'_0$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/256/figures/fig-05-l1-252.svg' | relative_url }}" alt="Hình vẽ Bài L1/252">
  <figcaption>Hệ con lắc xoắn bài L1/252</figcaption>
</figure>

**Hướng dẫn giải.** Có thể dùng phương pháp động lực học hoặc phương pháp bảo toàn năng lượng. Ở một vị trí bất kì (đĩa lệch một góc $\varphi$), thế năng của hệ $W_t = \dfrac{k\varphi^2}{2}$ và động năng của hệ $W_đ = \dfrac{I\omega^2}{2}$, với $I = \dfrac{mR^2}{2}$.

Cơ năng của hệ:
$$E = \frac{k\varphi^2}{2} + \frac{mR^2\omega^2}{2}.$$

Ở thời điểm ban đầu:
$$E_0 = \frac{k\varphi_0^2}{2} + \frac{mR^2\varphi_0^{\prime 2}}{2}.$$

Tại vị trí biên: $E_A = \dfrac{k\varphi_A^2}{2}$. Áp dụng định luật bảo toàn cơ năng $E_0 = E_A$, suy ra:
$$\varphi_A = \varphi_0\sqrt{1 + \frac{mR^2\varphi_0^{\prime 2}}{2k\varphi_0^2}} \quad \text{và} \quad E = E_0 = \frac{k\varphi_0^2}{2} + \frac{mR^2\varphi_0^{\prime 2}}{2}.$$

*(Lưu ý: với $I = \dfrac{mR^2}{2}$, động năng chính xác là $\dfrac{1}{2}I\omega^2 = \dfrac{mR^2\omega^2}{4}$, nên trong công thức $E_0$ và $\varphi_A$ hệ số tương ứng ở tử số sẽ có thêm nhân tử $\dfrac{1}{2}$; ở đây giữ nguyên biểu thức như bản in của Tạp chí.)*

**Nhận xét.** Các bạn có lời giải đúng: Đinh Văn Trung (Đắc Lắc), Lê Đức Dũng (Quảng Bình), Lê Hải Bình (Hà Nội), Lê Đăng Khoa (Bến Tre), Trương Minh Hải (Đồng Nai), Đàm Hữu Thu (Lương Văn Chánh), Lê Thành Bình (Ninh Bình), Lê Tiến Dũng (Quảng Trị), Nguyễn Đình Thắng, Đào Phúc Lâm (Yên Bái), Nguyễn Ngọc Đức, Trần Khắc Nguyên (Quảng Ngãi).

*MAI ANH*

## Bài L2/252

**Đề bài.** Có $3$ ampe kế giống nhau và $3$ vôn kế giống nhau mắc vào $1$ nguồn điện $(E, r)$ theo $2$ sơ đồ $a$ và $b$ vẽ như ở hình dưới.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/256/figures/fig-05-l2-252.svg' | relative_url }}" alt="Hình vẽ Bài L2/252">
  <figcaption>Hai sơ đồ mạch điện a và b của bài L2/252</figcaption>
</figure>

Trong $2$ cách mắc đều thấy vôn kế chỉ $6\text{V}$ và mạch ngoài tiêu thụ công suất $36\text{W}$.
a) Cách mắc nào lợi hơn?
b) Tìm số chỉ của vôn kế và ampe kế khi chỉ có $1$ ampe kế nối tiếp với $1$ vôn kế rồi mắc vào nguồn điện.

**Hướng dẫn giải.**

a) Theo sơ đồ a), $2$ đoạn $R_1 = R_{BC}$ và $R_2 = R_{CD}$ nối tiếp nhau nên điện trở ngoài $R = R_1 + R_2$ và dòng chính là $I$. Theo sơ đồ b), có $R_1 \parallel R_2$ nên:
$$R' = \frac{R_1 R_2}{R_1 + R_2} < R;$$
do đó dòng chính $I' > I$ và tổn hao ở mạch trong $I^{\prime 2}r > I^2 r$. Vì mạch ngoài tiêu thụ công suất giống nhau nên cách 1 (sơ đồ a) lợi hơn.

b) Ở sơ đồ a) ta có:
$$U_V = \frac{R_2 E}{r + R_1 + R_2} \quad \text{và} \quad P = \frac{(R_1 + R_2)E^2}{(r + R_1 + R_2)^2}.$$

Ở sơ đồ b) ta có:
$$U'_V = \frac{R_1 R_2 E}{rR_1 + rR_2 + R_1 R_2} \quad \text{và} \quad P' = \frac{R_1 R_2 (R_1 + R_2)E^2}{(rR_1 + rR_2 + R_1 R_2)^2}.$$

Theo đề bài $U_V = U'_V = 6\text{V}$ và $P' = P = 36\text{W}$, từ đó suy ra $r = R_1 = R_2 = 2\Omega$ và $E = 18\text{V}$.

Vì $R_1 = \dfrac{R_A}{2} = 2\Omega$ suy ra $R_A = 4\Omega$.

Vì $\dfrac{1}{R_2} = \dfrac{1}{R_A} + \dfrac{3}{R_V}$ nên ta có $R_V = 12\Omega$.

Từ đó số chỉ ampe kế sẽ là:
$$I_A = \frac{E}{r + R_A + R_V} = 1\text{A},$$
và số chỉ vôn kế là $I_A \cdot R_V = 12\text{V}$.

**Nhận xét.** Các bạn có lời giải đúng và gọn: Phạm Lê Minh, Khuat Nguyên Bình (Bắc Giang), Hoàng Văn Hậu (Tuyên Quang), Phạm Mạnh Hùng (Yên Bái), Nguyễn Quốc Dũng, Hồ Khánh Nam, Nguyễn Anh Phúc Đức (Nghệ An), Hồng Ngọc Tân (Trà Vinh), Nguyễn Minh Lực (Đà Nẵng), Phạm Văn Yên (Vĩnh Phúc), Lê Thanh Bình (Ninh Bình), Trương Quang Trí (Quảng Ngãi).

*MAI ANH*
