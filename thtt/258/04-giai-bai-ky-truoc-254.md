---
layout: thtt_article
title: "Giải bài kì trước (Các bài T1/254 – T10/254 và L1/254 – L2/254)"
slug: "04-giai-bai-ky-truoc-254"
section: "Giải bài kì trước"
author: "Tổ Nguyên, Việt Hải, Nguyễn Khắc Minh, Vũ Kim Thủy, Nguyễn Minh Hà, Nguyễn Văn Mậu, Đặng Hùng Thắng, Lê Thống Nhất, Nguyễn Minh Đức, Nguyễn Đăng Phát, Mai Anh"
issue: 258
month: "12"
year: 1998
magazine_pages: "4–12"
pages: "4–12"
lang: vi
permalink: /thtt/258/04-giai-bai-ky-truoc-254/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/258/photos/banner-giai-bai-ki-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kì trước">
</figure>

## Bài T1/254

**Đề bài.** Tìm nghiệm tự nhiên của phương trình
$$x^3 y^3 - 4xy^3 + y^2 + x^2 - 2y - 3 = 0.$$

**Lời giải.**
$$x^3 y^3 - 4xy^3 + y^2 + x^2 - 2y - 3 = 0 \quad (1)$$
$$(1) \Leftrightarrow x^2(xy^3 + 1) - 4(xy^3 + 1) + (y^2 - 2y + 1) = 0$$
$$\Leftrightarrow (xy^3 + 1)(x^2 - 4) + (y - 1)^2 = 0. \quad (2)$$

Ta thấy với $x, y \in \mathbb{N}$ thì $xy^3 + 1 > 0$, $(y - 1)^2 \ge 0$. Vậy để phương trình có nghiệm thì phải có $x^2 - 4 \le 0$. Nghĩa là $x$ chỉ có thể lấy các giá trị $0, 1, 2$.

- Với $x = 0$, phương trình $(1)$ trở thành:
  $$y^2 - 2y - 3 = 0.$$
  Giải phương trình này ta được $2$ nghiệm nguyên $y = 3$ và $y = -1$ (loại).

- Với $x = 1$, phương trình $(1)$ trở thành:
  $$3y^3 - y^2 + 2y + 2 = 0 \quad (3)$$
  $$\Leftrightarrow 3y^3 + 3 - (y - 1)^2 = 0.$$
  Nhưng với $y \in \mathbb{N}$ thì
  $$3y^3 + 3 > y^2 + 1 \ge (y - 1)^2,$$
  nghĩa là $3y^3 - y^2 + 2y + 2 > 0$ và $(3)$ vô nghiệm.

- Với $x = 2$, phương trình $(1)$ trở thành $y - 1 = 0$ hay $y = 1$.

Tóm lại, phương trình có $2$ nghiệm tự nhiên là $(0, 3)$ và $(2, 1)$.

**Nhận xét.**
1. Có trên $500$ lời giải gửi tới tòa soạn. Hầu hết các lời giải đều đúng.
2. Có một số bạn lí luận trong trường hợp $x = 1$ chưa được chuẩn xác.

*— TỔ NGUYÊN*

---

## Bài T2/254

**Đề bài.** Giải phương trình
$$\frac{1998 x^4 + x^4 \sqrt{x^2 + 1998} + x^2}{1997} = 1998. \quad (1)$$

**Lời giải.** Ta giải phương trình khi thay số $1998$ bởi $a > 1$:
$$ax^4 + x^4\sqrt{x^2 + a} + x^2 = a(a - 1) \quad (2)$$
$$\Leftrightarrow ax^4 + x^4\sqrt{x^2 + a} + x^2 + a - a^2 = 0$$
$$\Leftrightarrow x^4\left(a + \sqrt{x^2 + a}\right) + \left(\sqrt{x^2 + a} - a\right)\left(\sqrt{x^2 + a} + a\right) = 0$$
$$\Leftrightarrow \left(a + \sqrt{x^2 + a}\right)\left(x^4 + \sqrt{x^2 + a} - a\right) = 0$$
$$\Leftrightarrow x^4 + \sqrt{x^2 + a} - a = 0 \quad (3) \qquad \left(\text{do } a + \sqrt{x^2 + a} > 0\right)$$
$$\Leftrightarrow \left(x^2 + \frac{1}{2}\right)^2 - \left(\sqrt{x^2 + a} - \frac{1}{2}\right)^2 = 0$$
$$\Leftrightarrow \left(x^2 + \sqrt{x^2 + a}\right)\left(x^2 + 1 - \sqrt{x^2 + a}\right) = 0$$
$$\Leftrightarrow x^2 + 1 - \sqrt{x^2 + a} = 0 \quad (4) \qquad \left(\text{do } x^2 + \sqrt{x^2 + a} > 0\right)$$
$$\Leftrightarrow x^2 + 1 = \sqrt{x^2 + a}$$
$$\Leftrightarrow x^4 + x^2 + 1 - a = 0.$$

Giải phương trình này được nghiệm của $(2)$:
$$x^2 = \frac{\sqrt{4a - 3} - 1}{2} \quad \text{nên} \quad x = \pm \sqrt{\frac{\sqrt{4a - 3} - 1}{2}}.$$

Từ đó phương trình ban đầu $(1)$ có hai nghiệm:
$$x_1 = \sqrt{\frac{\sqrt{7989} - 1}{2}}, \qquad x_2 = -\sqrt{\frac{\sqrt{7989} - 1}{2}}.$$

**Nhận xét.**
1. Có thể biến đổi $(3)$ sang $(4)$ như sau:
   $$(x^2)^2 - \left(\sqrt{x^2 + a}\right)^2 + x^2 + \sqrt{x^2 + a} = \left(x^2 + \sqrt{x^2 + a}\right)\left(x^2 + 1 - \sqrt{x^2 + a}\right).$$
   Một số bạn đặt $y = \sqrt{x^2 + a}$ rồi giải phương trình bậc hai ẩn $y$, cách này hơi dài.
2. Khoảng $1/3$ số bạn mắc các khuyết điểm: tính toán sai dẫn đến phương trình vô nghiệm hoặc đáp số sai; không chú ý đến dấu hai vế khi bình phương hai vế nên tìm được $4$ nghiệm, thậm chí $5$ nghiệm.
3. Chú ý khi giải phương trình, nếu không biến đổi tương đương mà biến đổi hệ quả thì phải thử lại nghiệm để loại bỏ "nghiệm ngoại lai", còn khi chia cho biểu thức chứa ẩn phải xét các trường hợp kẻo mất nghiệm.
4. Nhiều bạn học sinh THCS trên cả nước (Yên Bái, Thái Nguyên, Phú Thọ, Vĩnh Phúc, Hà Tây, Hà Nội, Bắc Ninh, Bắc Giang, Hải Dương, Hải Phòng, Quảng Ninh, Nam Định, Ninh Bình, Thanh Hóa, Hà Tĩnh, Quảng Bình, Quảng Trị, Đắc Lắc, Quảng Nam, Bạc Liêu, Đồng Tháp, Cà Mau — tiêu biểu như Nguyễn Xuân Mạnh, Tạ Xuân Hiển, Trần Thế Thành, Phạm Đức Hiệp, Trần Đức Hiệu, Nguyễn Thùy Linh, Lương Thế Nhân, Trần Vũ Khanh…) có lời giải tốt.

*— VIỆT HẢI*

---

## Bài T3/254

**Đề bài.** Có $6$ bức tranh giống hệt nhau và $8$ pho tượng cũng giống hệt nhau được xếp thành một hàng ngang. Hỏi có bao nhiêu cách xếp khác nhau sao cho không có $2$ bức tranh nào ở cạnh nhau?

**Lời giải.** *(Dựa theo Nguyễn Hoàng Thạch, 9C THCS Ngọc Lâm, Gia Lâm, Hà Nội; Nguyễn Hải An, Vũ Hoàng Hiệp, 9 PTTH NK Trần Phú, Hải Phòng; Trần Vĩnh Hưng, 9/3 trường Nguyễn Du, Gò Vấp, TP Hồ Chí Minh; Hà Xuân Giáp, 9C THCS Lê Quý Đôn, Bỉm Sơn; Hoàng Lê Thành, 9A PTNK Hoằng Hóa; Nguyễn Đức Tài, 9A THCS Tây Đô, Vĩnh Lộc, Thanh Hóa; Lê Thế Trọng, 9D1 THCS Trung Tâm, Sông Công, Thái Nguyên.)*

Để có một cách xếp thỏa mãn yêu cầu đề bài, trước hết, ta xếp $8$ pho tượng (biểu thị bởi hình tròn) thành một hàng ngang; rồi sau đó, xếp $6$ bức tranh vào các vị trí $1, 2, \dots, 8, 9$ (xem hình dưới) sao cho ở mỗi vị trí chỉ có tối đa một bức tranh.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/258/figures/fig-04-t3-254.svg' | relative_url }}" alt="Sơ đồ xếp 8 pho tượng và 9 vị trí trống để đặt 6 bức tranh">
  <figcaption>Minh họa $8$ pho tượng và $9$ vị trí có thể đặt bức tranh (Bài T3/254).</figcaption>
</figure>

Do $8$ pho tượng giống hệt nhau nên chỉ có đúng một cách xếp chúng thành hàng ngang. Vì các bức tranh giống hệt nhau nên với mỗi cách lấy ra $6$ vị trí từ $9$ vị trí nói trên ta chỉ có đúng một cách xếp $6$ bức tranh vào $6$ vị trí đó. Vậy, số cách sắp xếp tranh – tượng thỏa mãn yêu cầu đề bài chính bằng số cách lấy ra $6$ vị trí từ $9$ vị trí, và bằng:
$$C_9^6 = \frac{9!}{6!3!} = 84 \text{ (cách)}.$$

**Nhận xét.**
1. Trong tổng số $66$ lời giải của các bạn học sinh bậc THCS mà tòa soạn nhận được, có $46$ lời giải sai do các bạn không phân biệt được hai cách xếp khác nhau hoặc không chỉ ra đúng cách xếp tranh – tượng để các yêu cầu của đề bài được thỏa mãn.
2. Ngoài các bạn đã nêu ở phần trên, một số bạn ở Hải Phòng, Nam Định, Thanh Hóa, TP Hồ Chí Minh, Quảng Ngãi, Hải Dương (như Hoàng Đức Giang Nguyên, Phạm Đức Hiệp, Lê Bảo Anh, Phùng Văn Thắng, Lê Nguyên Minh, Nguyễn Tiến Khải, Ngô Xuân Bách…) cũng có lời giải đúng.
3. Bằng phương pháp của lời giải trên, các bạn sẽ dễ dàng chứng minh được rằng: *"Có tất cả $C_{n+1}^m$ cách xếp $m$ bức tranh giống hệt nhau và $n$ pho tượng giống hệt nhau thành một hàng ngang sao cho không có $2$ bức tranh nào ở cạnh nhau"*. (Lưu ý rằng, với quy ước $C_n^k = 0$ khi $k > n$ thì điều kiện $m \le n + 1$ là không cần thiết!)

*— NGUYỄN KHẮC MINH*

---

## Bài T4/254

**Đề bài.** Cho tam giác đều $ABC$ cạnh $a$. Điểm $Q$ di động trên cạnh $AC$, điểm $P$ di động trên tia đối của tia $CB$ sao cho $AQ \cdot BP = a^2$. $AP$ cắt $BQ$ tại $M$. Chứng minh $MA + MC = MB$.

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/258/figures/fig-04-t4-254.svg' | relative_url }}" alt="Hình vẽ bài T4/254: tam giác đều ABC, điểm Q trên AC, P trên tia đối CB, M là giao điểm AP và BQ, tam giác đều BMD">
  <figcaption>Hình vẽ lời giải Bài T4/254.</figcaption>
</figure>

Từ giả thiết ta có:
$$AQ \cdot BP = a^2 = AB^2 \quad \text{nên} \quad \frac{BP}{AB} = \frac{AB}{AQ}.$$
Mà $\widehat{BAQ} = \widehat{ABP} = 60^\circ$ (cần hiểu theo hướng vị trí hình: $\widehat{BAQ} = \widehat{ABP}$ vì $\triangle ABC$ đều và $P$ nằm trên tia đối của tia $CB$, suy ra $\widehat{ABP} = 60^\circ$? Thực ra $P$ trên tia đối tia $CB$ nên $\widehat{ABP} = 60^\circ$? Lưu ý theo hình vẽ $P$ ở phía ngoài cạnh $BC$ kéo dài về phía $C$, tức tia đối của tia $CB$ có gốc $C$ hướng ra ngoài nên $\widehat{ABP} = \widehat{ABC} = 60^\circ = \widehat{BAQ}$).

Do đó $\triangle ABQ \sim \triangle BPA$ (c.g.c). Suy ra $\widehat{APB} = \widehat{ABQ}$.

Ta lại có:
$$\widehat{APB} + \widehat{CAP} = 60^\circ = \widehat{ABQ} + \widehat{QBC}.$$
Do vậy $\widehat{CAP} = \widehat{QBC}$. Từ đó suy ra tứ giác $ABCM$ nội tiếp. Ta có $\widehat{BAC} = \widehat{BMC} = 60^\circ$.

Dựng tam giác đều $BMD$ (như hình vẽ). Dễ thấy $\triangle BCD = \triangle BAM$ (c.g.c). Suy ra $CD = AM$.

Từ đó $MA + MC = MD = MB$ (đpcm).

**Nhận xét.**
1. Các lời giải gửi về đều đúng.
2. Nhiều bạn chứng minh theo cách sử dụng định lí Ptôlêmê. Bài này còn cách giải khác nữa.
3. Nhiều bạn học sinh ở Lào Cai, Yên Bái, Sơn La, Vĩnh Phúc, Bắc Giang, Bắc Ninh, Hải Phòng, Hải Dương, Hà Tây, Hà Nội, Hà Nam, Nam Định, Thanh Hóa, Nghệ An, Hà Tĩnh, Quảng Bình, Thừa Thiên – Huế, Quảng Ngãi, Khánh Hòa, Đắc Lắc, Bình Dương, Ninh Thuận, Đồng Nai, TP Hồ Chí Minh, Đồng Tháp (tiêu biểu như Nguyễn Đức Cường, Tạ Xuân Hiển, Lê Trung Dũng, Tô Thùy Linh, Ngô Thế Hùng, Trần Quốc Việt, Lê Quang Tuấn, Trương Đình Nhật, Tô Vũ Khánh Vinh…) có lời giải tốt.

*— VŨ KIM THỦY*

---

## Bài T5/254

**Đề bài.** Cho tam giác $ABC$ có $\widehat{A} = 60^\circ$. Tìm điểm $M$ sao cho $(\sqrt{3}MA + MB + MC)$ nhỏ nhất.

**Lời giải.** Xét phép quay sao cho tia $AC$ nằm giữa tia $AB$ và tia $AC'$ (hình vẽ):
$$Q_A^{120^\circ} : \begin{cases} C \mapsto C', \\ M \mapsto M'. \end{cases}$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/258/figures/fig-04-t5-254.svg' | relative_url }}" alt="Hình vẽ bài T5/254: phép quay tâm A góc 120 độ biến C thành C' và M thành M'">
  <figcaption>Hình vẽ lời giải Bài T5/254.</figcaption>
</figure>

Dễ thấy:
- $CM = C'M'$,
- $\sqrt{3}\,MA = MM'$,
- $B, A, C'$ thẳng hàng (vì $\widehat{BAC'} = 60^\circ + 120^\circ = 180^\circ$).

Vậy:
$$(\sqrt{3}\,MA + MB + MC)\ \min \Leftrightarrow (MM' + MB + M'C')\ \min$$
$$\Leftrightarrow (BM + MM' + M'C')\ \min$$
$$\Leftrightarrow B, M, M', C' \text{ thẳng hàng và được sắp xếp theo thứ tự trên}$$
$$\Leftrightarrow M \equiv A.$$

Tóm lại: $(\sqrt{3}\,MA + MB + MC)$ nhỏ nhất khi và chỉ khi $M$ trùng $A$ và giá trị nhỏ nhất đó bằng $BC' = AB + AC$.

**Nhận xét.**
1. Có $4$ bạn giải sai.
2. Khá nhiều bạn nhận thấy bài toán này chỉ là trường hợp đặc biệt của bài toán tổng quát: *Cho tam giác $ABC$ và ba số dương $x, y, z$. Tìm điểm $M$ sao cho $(xMA + yMB + zMC)$ nhỏ nhất.* Bài toán tổng quát này đã được giải trên báo TH&TT (9/1994). Tuy nhiên, dựa vào lời giải của bài toán tổng quát để giải cụ thể bài toán này cũng không phải là việc quá dễ. Một số bạn đã không chỉ đúng vị trí cần tìm của $M$ là $A$.
3. Bạn *Nguyễn Tuấn Khải* (trường Trần Hưng Đạo, Quảng Ngãi) đã trông thấy bóng dáng của bài toán tổng quát sau: *Cho tam giác $ABC$. Tìm điểm $M$ sao cho $\left(2\cos\frac{A}{2}\cdot MA + MB + MC\right)$ nhỏ nhất.* Để giải bài toán này, bạn Khải đã thay phép quay $Q_A^{120^\circ}$ bởi phép quay $Q_A^{180^\circ - A}$.
4. Các bạn có lời giải tốt tiêu biểu: Vũ Ngọc Dũng (Nghệ An), Nguyễn Khánh Nam (Khánh Hòa), Vũ Ngọc Minh, Triệu Tuấn Đạt (Hải Phòng), Trần Anh Dũng (Hà Nội), Lê Tâm (Hà Tĩnh), Trần Đức Hiệu (Nam Định), Nguyễn Tuấn Dương, Bùi Duy Dương (Hải Dương), Nguyễn Văn Tiến (Bắc Ninh).

*— NGUYỄN MINH HÀ*

---

## Bài T6/254

**Đề bài.** Xét các số thực $x, y, z, t$ thỏa mãn điều kiện:
$$(x + y)(z + t) + xy + 88 = 0.$$
Tìm giá trị nhỏ nhất của biểu thức
$$A = x^2 + 9y^2 + 6z^2 + 24t^2.$$

**Lời giải.** *(Của đa số các bạn.)*
Từ giả thiết $(x + y)(z + t) + xy + 88 = 0$ suy ra $4(x + y)(z + t) + 4xy + 352 = 0$. Do đó ta có:
$$\begin{aligned}
A + 4(x + y)(z + t) + 4xy &= x^2 + 9y^2 + 6z^2 + 24t^2 + 4xz + 4xt + 4yz + 4yt + 4xy \\
&= x^2 + 4x(z + y + t) + 4(z + y + t)^2 + 4y^2 - 4yz + z^2 \\
&\quad + z^2 - 8zt + 16t^2 + y^2 - 4yt + 4t^2 \\
&= [x + 2(z + y + t)]^2 + (2y - z)^2 + (z - 4t)^2 + (y - 2t)^2 \ge 0.
\end{aligned}$$
Vậy $A \ge 352$.

Đẳng thức xảy ra khi và chỉ khi
$$\begin{cases}
2y - z = 0, \\
z - 4t = 0, \\
y - 2t = 0, \\
x + 2y + 2z + 2t = 0, \\
(x + y)(z + t) + xy + 88 = 0.
\end{cases}$$
Giải hệ phương trình trên ta thu được $(x, y, z, t)$ bằng $(14, -2, -4, -1)$ hoặc $(-14, 2, 4, 1)$.

**Nhận xét.** Nhiều bạn ở Vĩnh Phúc, Đắc Lắc, Hà Nội, Bắc Ninh, Hải Dương, TP Hồ Chí Minh, Bà Rịa – Vũng Tàu, Thanh Hóa, Thừa Thiên – Huế, Hà Tây, Hòa Bình, Khánh Hòa, Hải Phòng, Ninh Thuận, Nam Định, Nghệ An, Biên Hòa, Hà Giang (như Nguyễn Thị Hương Lan, Phan Hồ Thế Nam, Hoàng Tùng, Phạm Tuấn Anh, Lương Anh Hùng, Lê Đức Hân, Trần Hoàng Đức Chính, Nguyễn Duy Hùng, Vũ Anh Hải…) có lời giải tốt.

*— NGUYỄN VĂN MẬU*

---

## Bài T7/254

**Đề bài.** Một hòm đựng $100$ tấm thẻ đánh số từ $1$ đến $100$. Chọn ngẫu nhiên $3$ tấm thẻ rồi cộng ba số ghi trên ba tấm thẻ ấy lại. Tính xác suất để ta thu được một số chia hết cho $3$.

**Lời giải.** *(Của bạn Lê Bảo Anh, 9A7, THCS Trần Phú, Hải Phòng.)*
Dễ dàng thấy rằng tổng của ba số nguyên dương $a + b + c$ chia hết cho $3$ khi và chỉ khi hoặc $3$ số đồng dư theo $\bmod 3$ hoặc $3$ số có số dư khác nhau đôi một theo $\bmod 3$.

Có $34$ số chia $3$ dư $1$, $33$ số chia $3$ dư $2$ và $33$ số chia hết cho $3$ *(trong bản in gốc có nhầm nhẹ số lượng dư 1 và dư 2 nhưng giá trị tổng không đổi)*. Do đó có
$$C_{33}^3 + C_{34}^3 + C_{33}^3 = 16896$$
khả năng rút được ba tấm thẻ chia cho $3$ có cùng số dư, và có
$$33 \cdot 33 \cdot 34 = 37026$$
khả năng rút được ba tấm thẻ khi chia cho $3$ cho ta các số dư khác nhau. Do đó xác suất cần tìm là:
$$\frac{16896 + 37026}{C_{100}^3} = \frac{53922}{161700} \approx 0{,}3334.$$

**Nhận xét.**
1. Xác suất *giải sai* bài toán xác suất nói trên xấp xỉ là $\frac{32}{85} \approx 0{,}376$.
2. Các bạn có lời giải tốt tiêu biểu: Phạm Doanh Tuyên (Vĩnh Phúc), Nguyễn Thị Lan (Hà Tây), Hà Minh Ngọc, Nguyễn Hải Nam (Đồng Nai), Nguyễn Văn Bình (Quảng Bình), Hoàng Đức Giang Nguyên, Phạm Hồng Thịnh (Hải Phòng), Lê Thọ Kha, Đào Thị Mỹ Châu (Quảng Trị), Nguyễn Anh Phúc Đức (Nghệ An), Nguyễn Trường Phái (Yên Bái), Trần Hoàng Đức Chính, Lê Trung Kiên (Thừa Thiên – Huế), Trần Vĩnh Hưng, Trần Đình Nguyên, Phạm Tuấn Anh (TP Hồ Chí Minh).
3. Bài toán trên có thể tổng quát như sau: *"Một hòm đựng $n$ tấm thẻ đánh số $1, 2, \dots, n$. Chọn ngẫu nhiên $p$ tấm thẻ (ở đó $p$ là số nguyên tố lẻ) rồi cộng các số ghi trên $p$ tấm thẻ ấy lại. Tính xác suất để ta được một số chia hết cho $p$."*
   Đáp số là:
   $$P = \frac{k + \dfrac{C_n^p - k}{p}}{C_n^p}, \qquad \text{ở đó } k = \left[\frac{n}{p}\right].$$
   Các bạn có thể tham khảo bài *"Dùng cái ảo để đếm cái thật"* trên TH&TT số 4 (250)/1998 để tìm lời giải bài toán tổng quát này.
4. Giả sử ta tiến hành $n$ đợt rút thẻ (mỗi đợt rút thẻ bao gồm chọn $3$ tấm thẻ rồi cộng các số ghi trên ba tấm thẻ ấy lại). Đợt rút thẻ được gọi là "thành công" nếu ta thu được một số chia hết cho $3$. Gọi $k$ là số đợt rút thẻ "thành công". Khi đó tỉ số $f_n = \frac{k}{n}$ được gọi là tần suất thành công trong $n$ đợt rút thẻ. Một định lí quan trọng của lí thuyết xác suất đã khẳng định rằng khi $n \to \infty$ thì tần suất $f_n$ dần tới xác suất lí thuyết (Luật số lớn Becnuli). Rất hoan nghênh bạn *Nguyễn Hải Nam* (11 chuyên toán, PTTH Lương Thế Vinh, Biên Hòa, Đồng Nai) đã gửi tới một chương trình (viết bằng ngôn ngữ Pascal) để mô phỏng việc rút thẻ trên máy tính. Tôi đã cho chạy thử chương trình này và thấy máy tính thực hiện một triệu đợt rút thẻ chỉ mất có $5$ giây và cho ta tần suất thành công là $0{,}33348\dots$ Kết quả thực nghiệm này rất phù hợp với luật số lớn.
5. Rất tiếc là trong chương trình phổ thông trung học của nước ta hiện nay (chương trình không phân ban dùng cho phần lớn học sinh) không có xác suất thống kê. Đây là một điều bất hợp lí vì các kiến thức cơ sở của xác suất và thống kê đã được UNESCO khẳng định là thiết thực và cần thiết cho học vấn phổ thông.

*— ĐẶNG HÙNG THẮNG*

---

## Bài T8/254

**Đề bài.** Tính các góc của tam giác $ABC$ biết rằng:
$$\begin{cases}
A > B > C, \\
\cos 3A + \cos 3B + \cos 3C = 1, & (1) \\
\sin 5A + \sin 5B + \sin 5C = 0. & (2)
\end{cases}$$

**Lời giải.** Vì $A > B > C$ nên $A > \frac{\pi}{3}$, $0 < B < \frac{\pi}{2}$, $0 < C < \frac{\pi}{3}$.

Do đó $0 < \frac{3B}{2} < \frac{3\pi}{4}$ và $0 < \frac{3C}{2} < \frac{\pi}{2} \Rightarrow \sin\frac{3B}{2} > 0$ và $\sin\frac{3C}{2} > 0$.

Ta có:
$$(1) \Leftrightarrow \sin\frac{3A}{2}\sin\frac{3B}{2}\sin\frac{3C}{2} = 0.$$
Kết hợp với kết quả trên ta có $\sin\frac{3A}{2} = 0$, mà $\frac{\pi}{3} < A < \pi$ nên $\frac{\pi}{2} < \frac{3A}{2} < \frac{3\pi}{2}$. Vậy:
$$\sin\frac{3A}{2} = 0 \Leftrightarrow \frac{3A}{2} = \pi \Leftrightarrow A = \frac{2\pi}{3}.$$

Mặt khác:
$$(2) \Leftrightarrow \cos\frac{5A}{2}\cos\frac{5B}{2}\cos\frac{5C}{2} = 0.$$
Vì $A = \frac{2\pi}{3}$ nên $B + C = \frac{\pi}{3}$, mà $B > C$ suy ra $0 < C < \frac{\pi}{6} \Leftrightarrow 0 < \frac{5C}{2} < \frac{5\pi}{12} < \frac{\pi}{2}$, do đó $\cos\frac{5C}{2} > 0$ (và $\cos\frac{5A}{2} = \cos\frac{5\pi}{3} = \frac{1}{2} \ne 0$).

Từ đó $(2) \Leftrightarrow \cos\frac{5B}{2} = 0$, mà $0 < B < \frac{\pi}{3} \Leftrightarrow 0 < \frac{5B}{2} < \frac{5\pi}{6}$ nên $\frac{5B}{2} = \frac{\pi}{2} \Leftrightarrow B = \frac{\pi}{5}$.

Vậy $C = \pi - (A + B) = \frac{2\pi}{15}$.

Tóm lại: $A = \frac{2\pi}{3}$, $B = \frac{\pi}{5}$, $C = \frac{2\pi}{15}$.

**Nhận xét.** Rất nhiều bạn tham gia giải và hầu hết giải đúng. Các hệ thức $(1)$ và $(2)$ là quen thuộc với các bạn đang ôn thi vào Đại học.

*— LÊ THỐNG NHẤT*

---

## Bài T9/254

*(Bản in gốc ghi nhầm tiêu đề là Bài T9/258.)*

**Đề bài.** Cho tam giác có diện tích $S$, độ dài các cạnh $a, b, c$ và $n$ là số nguyên dương. Chứng minh:
$$a^{2n} + b^{2n} + c^{2n} \ge 3\left(\frac{4}{\sqrt{3}}\right)^n S^n + (a - b)^{2n} + (b - c)^{2n} + (c - a)^{2n}.$$

**Lời giải.** Trước hết ta chứng minh các bất đẳng thức (BĐT) sau:

**Bất đẳng thức 1.** Nếu $x > y \ge 0$ và $n$ là số nguyên dương thì $x^n - y^n \ge (x - y)^n$.

*Chứng minh.* Thật vậy, theo khai triển nhị thức Niuton:
$$x^n = (x - y + y)^n = (x - y)^n + y^n + \sum_{i=1}^{n-1} C_n^i (x - y)^i y^{n-i} \ge (x - y)^n + y^n.$$
Dấu "$=$" xảy ra khi và chỉ khi hoặc $y = 0$ hoặc $y > 0, n = 1$.

**Bất đẳng thức 2.** Nếu $x, y, z$ là các số thực không âm và $n$ là số nguyên dương thì
$$\frac{x^n + y^n + z^n}{3} \ge \left(\frac{x + y + z}{3}\right)^n.$$

*Chứng minh.* Quy nạp theo $n$. Ta có:
$$(x - y)(x^n - y^n) \ge 0, \quad (y - z)(y^n - z^n) \ge 0, \quad (z - x)(z^n - x^n) \ge 0.$$
Cộng lại, suy ra:
$$\frac{x^{n+1} + y^{n+1} + z^{n+1}}{3} \ge \left(\frac{x + y + z}{3}\right)\left(\frac{x^n + y^n + z^n}{3}\right) \ge \left(\frac{x + y + z}{3}\right)^{n+1}.$$
Với $n \ge 2$ dấu "$=$" xảy ra khi và chỉ khi $x = y = z$.

**Bất đẳng thức 3.** Với bất kì $x, y, z$ là các số thực không âm ta có
$$xy + yz + zx \ge \sqrt{3xyz(x + y + z)}.$$

*Chứng minh.* Do ta có:
$$(xy + yz + zx)^2 - 3xyz(x + y + z) = \frac{1}{2}\left[(xy - yz)^2 + (yz - zx)^2 + (zx - xy)^2\right] \ge 0.$$

**Áp dụng vào bài toán.** Đặt $p = \frac{1}{2}(a + b + c)$. Theo BĐT 1 ta có:
$$a^{2n} \ge (b - c)^{2n} + \left(a^2 - (b - c)^2\right)^n = (b - c)^{2n} + 4^n\big((p - b)(p - c)\big)^n.$$
Tương tự:
$$b^{2n} \ge (c - a)^{2n} + 4^n\big((p - c)(p - a)\big)^n,$$
$$c^{2n} \ge (a - b)^{2n} + 4^n\big((p - a)(p - b)\big)^n.$$
Do đó:
$$a^{2n} + b^{2n} + c^{2n} \ge (b - c)^{2n} + (a - b)^{2n} + (c - a)^{2n} + 4^n\left[\big((p - a)(p - b)\big)^n + \big((p - b)(p - c)\big)^n + \big((p - c)(p - a)\big)^n\right]. \quad (*)$$

Mặt khác theo BĐT 2, BĐT 3 và công thức Hêrông:
$$\begin{aligned}
\big((p - a)(p - b)\big)^n + \big((p - b)(p - c)\big)^n + \big((p - c)(p - a)\big)^n &\ge 3\left(\frac{(p - a)(p - b) + (p - b)(p - c) + (p - c)(p - a)}{3}\right)^n \quad (**) \\
&\ge 3\left(\frac{\sqrt{(p - a)(p - b)(p - c)p}}{\sqrt{3}}\right)^n = 3\left(\frac{S}{\sqrt{3}}\right)^n.
\end{aligned}$$

Từ $(*)$ và $(**)$ chúng ta nhận được bất đẳng thức cần phải chứng minh. Dấu "$=$" xảy ra khi và chỉ khi $a = b = c$.

**Nhận xét.**
1. Trong gần $100$ bạn gửi lời giải tới tòa soạn chỉ có vài bạn bị mắc một số sai sót nhỏ. Lời giải được trình bày ở trên thuộc phạm vi kiến thức của THCS.
2. Trong BĐT 2, chúng ta đã sử dụng phương pháp được dùng khi chứng minh bất đẳng thức Trêbusép. Hay có thể nói BĐT 2 là một hệ quả của việc áp dụng bất đẳng thức Trêbusép $(n - 1)$ lần.
3. BĐT 1 và BĐT 2 vẫn còn đúng nếu chỉ có giả thiết $n \in \mathbb{R}, n \ge 1$. Thật vậy ta có:
   $$\frac{y^n}{x^n} \le \frac{y}{x}, \qquad \frac{(x - y)^n}{x^n} \le \frac{x - y}{x}.$$
   Cộng lại, suy ra $x^n \ge y^n + (x - y)^n$. Còn BĐT 2 được suy ra từ bất đẳng thức Jensen của hàm số lõm $y = x^n$, $x \ge 0$.
4. Nhiều bạn học sinh ở Yên Bái, Hòa Bình, Hà Nam, Hải Dương, Nam Định, Hải Phòng, Vĩnh Phúc, Thanh Hóa, Hà Tĩnh, Quảng Bình, Quảng Trị, Thừa Thiên – Huế, Quảng Nam, TP Hồ Chí Minh, Khánh Hòa, Bà Rịa – Vũng Tàu, Bạc Liêu (như Triệu Thanh Hải, Đỗ Quang Dương, Trần Quốc Việt, Vũ Ngọc Minh, Trần Chí Hòa, Lê Viết Quốc, Phạm Tuấn Anh, Lương Anh Hùng…) có lời giải gọn gàng.

*— NGUYỄN MINH ĐỨC*

---

## Bài T10/254

**Đề bài.** Tứ diện $OABC$ vuông ở $O$ ($OA, OB, OC$ vuông góc với nhau từng đôi một), $OA = a, OB = b, OC = c$. Gọi $r$ là bán kính mặt cầu nội tiếp tứ diện đó. Chứng minh bất đẳng thức sau:
$$\frac{1}{r} \ge \frac{1}{a} + \frac{1}{b} + \frac{1}{c} + \frac{3\sqrt{3}}{a + b + c}. \quad (*)$$
Dấu đẳng thức xảy ra khi nào?

**Lời giải.** *(Của Vũ Quý Lộc, 12A4 Lê Quý Đôn, Đà Nẵng và một số bạn khác.)*
Hạ đường cao $OH$ và đặt $OH = h$; thế thì $a, b, c$ và $h$ là độ dài các đường cao hạ từ các đỉnh $A, B, C$ và $O$ của tứ diện $OABC$ (vuông ở $O$). Ta có hệ thức sau (sử dụng công thức thể tích hình chóp):
$$\frac{1}{r} = \frac{1}{a} + \frac{1}{b} + \frac{1}{c} + \frac{1}{h}. \quad (1)$$
Từ đó suy ra BĐT $(*)$ cần chứng minh tương đương với BĐT sau:
$$\frac{1}{h} \ge \frac{3\sqrt{3}}{a + b + c}. \quad (**)$$

Mặt khác, trong tứ diện $OABC$ vuông ở $O$ ta có hệ thức sau:
$$\frac{1}{h^2} = \frac{1}{a^2} + \frac{1}{b^2} + \frac{1}{c^2}. \quad (2)$$
Áp dụng BĐT Cô-si cho ba số dương, ta được các BĐT sau:
$$\frac{1}{a^2} + \frac{1}{b^2} + \frac{1}{c^2} \ge 3\sqrt[3]{\frac{1}{a^2 b^2 c^2}}, \quad (3)$$
$$(a + b + c)^2 \ge 9\sqrt[3]{a^2 b^2 c^2}. \quad (4)$$

Từ $(2)$, $(3)$ và $(4)$ ta được BĐT $(**)$ cần tìm (đpcm).

Dấu đẳng thức đạt được khi và chỉ khi $a = b = c$, tức là tứ diện $OABC$ vuông cân ở $O$.

**Nhận xét.**
1. Có $194$ bạn tham gia giải bài toán này. Hầu hết đều sử dụng BĐT Cô-si hoặc BĐT Bunhiacốpski ở dạng này hoặc dạng kia. Nhìn chung các lời giải còn dài vì chưa biết sử dụng các hệ thức $(1)$ và $(2)$ trong tứ diện vuông.
2. Các bạn *Trần Chí Hòa* (12T, PTTH Đồng Hới, Quảng Bình), *Lê Huyền Đức* và *Lương Anh Hùng* (12A1, PTTH Vũng Tàu) đã chứng minh đúng BĐT sau đây, tổng quát hóa BĐT $(*)$ nêu trong đề toán:
   $$\frac{1}{r^n} \ge \left(\frac{1}{a} + \frac{1}{b} + \frac{1}{c}\right)^n + \left(\frac{3\sqrt{3}}{a + b + c}\right)^n \left[(\sqrt{3} + 1)^n - (\sqrt{3})^n\right]. \quad (*')$$
   Khi $n = 1$, ta được BĐT $(*)$ cần chứng minh trong đề toán. Rất hoan nghênh các bạn Hòa, Hùng và Huyền đã có ý thức tìm tòi và phát hiện một kết quả khái quát hóa đề toán T10/254. Việc chứng minh BĐT $(*')$ không khó khăn lắm, mong các bạn khác hãy tự chứng minh.
3. Ngoài $4$ bạn đã nêu tên ở trên, các bạn Nguyễn Thị Lan (Hà Tây), Nguyễn Thị Hường, Phạm Ngọc Lợi (Hải Dương), Nguyễn Hải Anh (Hải Phòng), Cao Xuân Sinh (Thanh Hóa) có lời giải tốt.

*— NGUYỄN ĐĂNG PHÁT*

---

## Bài L1/254

**Đề bài.** Đoàn tàu dài $50\,\text{m}$ chuyển động đều với vận tốc $4\,\text{m/s}$. Ôtô chuyển động nhanh dần đều với gia tốc $1\,\text{m/s}^2$. Khi ôtô còn cách đoàn tàu $40\,\text{m}$ thì nó đạt vận tốc $3\,\text{m/s}$. Tìm vận tốc của ôtô khi ôtô:
- vừa gặp đoàn tàu;
- vừa vượt qua đoàn tàu.

**Hướng dẫn giải.** Chọn trục tọa độ $Ox$ trùng với đường thẳng chuyển động, gốc tọa độ $O$ tại vị trí ôtô khi nó cách đoàn tàu $40\,\text{m}$, chiều dương là chiều chuyển động của ôtô, gốc thời gian là thời điểm ôtô đạt vận tốc $3\,\text{m/s}$.

Phương trình chuyển động của ôtô: $x_1 = 3t + \frac{t^2}{2}$. Vận tốc của ôtô: $v_1 = 3 + t$.

Có hai trường hợp:

**a) Ôtô và đoàn tàu chuyển động cùng chiều** (và dĩ nhiên là đoàn tàu ở phía trước ôtô): Phương trình chuyển động của đuôi tàu và của đầu tàu là $x_2 = 40 + 4t$ và $x_3 = 40 + 50 + 4t = 90 + 4t$.
- Khi ôtô vừa gặp đoàn tàu: $x_1 = x_2 \Rightarrow t = 10\,\text{s}$ (loại nghiệm âm) $\Rightarrow v_1 = 13\,\text{m/s}$.
- Khi ôtô vượt qua đoàn tàu: $x_1 = x_3 \Rightarrow t \approx 14{,}5\,\text{s}$ (loại nghiệm âm) $\Rightarrow v_1 \approx 17{,}5\,\text{m/s}$.

**b) Ôtô và đoàn tàu chuyển động ngược chiều:** Phương trình chuyển động của đầu tàu và đuôi tàu là $x'_2 = 40 - 4t$ và $x'_3 = 90 - 4t$.
- Khi ôtô vừa gặp đoàn tàu: $x_1 = x'_2 \Rightarrow t \approx 4{,}4\,\text{s}$ (loại nghiệm âm) $\Rightarrow v'_1 \approx 7{,}4\,\text{m/s}$.
- Khi ôtô vượt qua đoàn tàu: $x_1 = x'_3 \Rightarrow t \approx 8{,}1\,\text{s}$ (loại nghiệm âm) $\Rightarrow v'_1 \approx 11{,}1\,\text{m/s}$.

**Nhận xét.** Các bạn có lời giải đầy đủ và đúng tiêu biểu: Vũ Thanh Tùng, Trần Tân Nam, Nguyễn Đức Toàn, Lê Tuấn Hưng, Đỗ Thanh Hà (Vĩnh Phúc); Nguyễn Đức Hà (Hà Tĩnh); Tăng Tự Tiến (Hải Dương); Lê Minh Tuấn, Phan Văn Minh (Hà Nội); Hồ Khánh Nam (Nghệ An); Nguyễn Minh Sang (Phú Thọ).

*— MAI ANH*

---

## Bài L2/254

**Đề bài.** Cho mạch điện hình bên, vôn kế nhiệt thuần điện trở $R_V \ne \infty$; ampe kế nhiệt thuần điện trở $R_A \ne 0$. Bỏ qua điện trở dây nối và các ngắt $K, K'$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/258/figures/fig-04-l2-254.svg' | relative_url }}" alt="Sơ đồ mạch điện xoay chiều bài L2/254 với đèn R, vôn kế R_V, ampe kế R_A, tụ điện C, cuộn dây L, r = 3 ohm và các khóa K, K'">
  <figcaption>Sơ đồ mạch điện Bài L2/254 ($u = U\sqrt{2}\sin 100\pi t\,\text{(V)}$, $L, r = 3\,\Omega$).</figcaption>
</figure>

1. Lúc đầu nối $K$ và $K'$ với $N$, thấy đèn sáng đúng mức và ampe kế chỉ $4\,\text{A}$. Sau đó chuyển $K$ sang nối với $M$, thấy đèn chỉ tiêu thụ $64\%$ công suất định mức, vôn kế chỉ $24\,\text{V}$, công suất nguồn điện tăng $20\%$ so với lúc đầu. Tính các giá trị định mức $P_{\text{đm}}, U_{\text{đm}}$ của đèn, các điện trở $R, R_A, R_V$ và hiệu điện thế hiệu dụng $U$ của nguồn điện.
2. Tính $L$ và $C$ biết rằng nếu sau đó chuyển $K'$ sang nối với $N'$ thì cường độ dòng điện qua tụ điện sớm pha $60^\circ$ so với $u$ và dù tăng hay giảm $C$ cũng làm cho hiệu điện thế $U_C$ ở tụ điện giảm.

**Hướng dẫn giải.**

**1)** Lúc đầu $K$ và $K'$ nối với $N$, ta có sơ đồ 1: $R\text{ nt }(R_A \parallel R_V)$. Sau đó $K$ sang nối với $M$, ta có sơ đồ 2: $(R \parallel R_V)\text{ nt }R_A$.

Theo đề bài:
$$P_{\text{đ}2} = \frac{64}{100}P_{\text{đm}} \Leftrightarrow \frac{24^2}{R} = \frac{64}{100}\frac{U_{\text{đm}}^2}{R} \Rightarrow U_{\text{đm}} = 30\,\text{V}.$$

Mặt khác công suất nguồn điện:
$$P_2 = \left(1 + \frac{20}{100}\right)P_1 = \frac{6}{5}P_1 \Rightarrow I_2 = \frac{6}{5}I_{\text{đm}} \quad (\text{vì ở sơ đồ 1, } I_1 = I_{\text{đm}})$$
và điện trở toàn mạch ở hai sơ đồ là:
$$R_1 = \frac{6}{5}R_2 \Rightarrow \left(R + \frac{R_A R_V}{R_A + R_V}\right) = \frac{6}{5}\left(\frac{R R_V}{R + R_V} + R_A\right) \Rightarrow 15R = 6(R_A + R_V). \quad (1)$$

Ở sơ đồ 2 ta có:
$$\frac{R}{R_V} = \frac{I_{V2}}{I_{\text{Đ}2}} = \frac{I_2}{I_{\text{Đ}2}} - 1 \Rightarrow \frac{R}{R_V} = \frac{6}{5}I_{\text{đm}} \cdot \frac{U_{\text{đm}}}{24 I_{\text{đm}}} - 1 = \frac{1}{2} \Leftrightarrow R = \frac{R_V}{2} = 2R_A \quad (\text{chú ý đến } (1)).$$

Theo sơ đồ 1:
$$\frac{I_{V1}}{I_{A1}} = \frac{R_A}{R_V} = \frac{1}{4} \Rightarrow I_{V1} = \frac{I_{A1}}{4} = 1\,\text{A}.$$

Suy ra:
- $I_{\text{đm}} = I_{V1} + I_{A1} = 1 + 4 = 5\,\text{A}$;
- $P_{\text{đm}} = U_{\text{đm}} \cdot I_{\text{đm}} = 30 \cdot 5 = 150\,\text{W}$;
- $R = \dfrac{U_{\text{đm}}}{I_{\text{đm}}} = \dfrac{30}{5} = 6\,\Omega$; $R_V = 2R = 12\,\Omega$; $R_A = \dfrac{R}{2} = 3\,\Omega$;
- $U = U_{\text{đm}} + I_{A1} \cdot R_A = 30 + 4 \cdot 3 = 42\,\text{V}$.

**2)** Khi $K$ ở $M$ và $K'$ ở $N'$, ta có sơ đồ 3: $R_3\text{ nt }C\text{ nt }L$, với
$$R_3 = R_2 + r = \left(\frac{R R_V}{R + R_V} + R_A\right) + r = 7 + 3 = 10\,\Omega.$$

Ta có:
$$U_C = I Z_C = \frac{U}{\sqrt{R_3^2 + \left(\omega L - \dfrac{1}{\omega C}\right)^2}} \cdot \frac{1}{\omega C} \Rightarrow U_C = \frac{U}{\sqrt{\omega^2 C^2 (100 + \omega^2 L^2) - 2\omega^2 L C + 1}} = \frac{U}{B}.$$

Ta thấy $U_C \max \Leftrightarrow B \min \Leftrightarrow$
$$\omega C = \frac{L\omega}{100 + \omega^2 L^2}. \quad (1)$$

Mặt khác theo đề bài:
$$\tan\varphi = \frac{\omega L - \dfrac{1}{\omega C}}{R_3} = \tan(-60^\circ) = -\sqrt{3}. \quad (2)$$

Từ $(1)$ và $(2)$ suy ra:
$$L = \frac{1}{10\sqrt{3}\,\pi}\,\text{H} \approx 18{,}4\,\text{mH} \qquad \text{và} \qquad C = \frac{\sqrt{3}}{4\pi}\cdot 10^{-3}\,\text{F} \approx 137{,}8\,\mu\text{F}.$$
*(Chú ý: có thể dùng phương pháp giản đồ véctơ.)*

**Nhận xét.** Các bạn có lời giải đúng tiêu biểu: Lê Cường, Trịnh Trọng Kiên (ĐHKHTN – ĐHQG Hà Nội); Đào Anh Đức, Trần Tiến Dũng, Lương Minh Đức, Nguyễn Quốc Dũng, Nguyễn Anh Phúc Đức (Nghệ An); Trương Hữu Cát (Hà Tĩnh); Phạm Văn Tập (Hải Phòng); Đỗ Văn Bảo, Trần Hoài Nam, Hoàng Thế Hưng (Vĩnh Phúc); Trần Thế Hiệp (Vĩnh Long); Lê Thanh Bình (Ninh Bình); Đào Duy Khánh (Đồng Nai).

*— MAI ANH*
