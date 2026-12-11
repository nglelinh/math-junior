---
layout: thtt_article
title: "Giải bài kì trước (Các bài T1/258 – T10/258 và L1/258 – L2/258)"
slug: "03-giai-bai-ky-truoc-258"
section: "Giải bài kì trước"
author: "Nhiều tác giả"
issue: 262
month: "04"
year: 1999
magazine_pages: "4–11"
pages: "4–11"
lang: vi
permalink: /thtt/262/03-giai-bai-ky-truoc-258/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/262/photos/banner-giai-bai-ki-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kì trước">
</figure>

## Các lớp THCS

### Bài T1/258

> **Đề bài.** Cho $a, b, c$ là các số nguyên dương thỏa mãn
> $$a^2 + b^2 = c^2(1 + ab).$$
> Chứng minh rằng $a \ge c$ và $b \ge c$.

**Lời giải.**

*Cách 1* *(theo Lê Chí Kiên, 9B, THCS Việt Trì, Phú Thọ).* Điều kiện của đề bài cho ta:
$$a^2 - abc^2 + b^2 - c^2 = 0.$$

Xét phương trình bậc hai
$$x^2 - bc^2 x + b^2 - c^2 = 0. \qquad (1)$$

Ta thấy $a$ là một nghiệm của $(1)$. Theo định lí Viét nó còn một nghiệm $a'$ nữa sao cho:
$$\begin{cases} a + a' = bc^2 & (2) \\ a \cdot a' = b^2 - c^2 & (3) \end{cases}$$

Do $(2)$ ta thấy $a'$ là số nguyên và theo $(1)$ ta có:
$$a'^2 - bc^2 a' + b^2 - c^2 = 0 \quad \text{hay} \quad c^2(ba' + 1) = b^2 + a'^2 > 0,$$
suy ra $ba' + 1 > 0$ hay $a' > \dfrac{-1}{b} \ge -1$.

Vậy $a' \ge 0$ hay $aa' \ge 0 \implies b \ge c$ (do $(3)$).

Chứng minh một cách tương tự (do vai trò bình đẳng của $a$ và $b$) ta cũng có $a \ge c$.

*Cách 2* *(theo Nguyễn Đình Hòa, 9B, THCS Việt Trì, Phú Thọ).* Ta có:
$$a^2 + b^2 = c^2(1 + ab) \qquad (1)$$
$$\iff b^2 - c^2 = a(bc^2 - a). \qquad (2)$$

Giả sử $b < c$. Từ $(2)$ suy ra $a(bc^2 - a) < 0 \implies a > bc^2$ $(3)$. Từ $(1)$ ta có:
$$c^2 - b^2 = a(a - bc^2) \ge a > bc^2 \quad (\text{do } (3)).$$

Vậy có $c^2 - b^2 - bc^2 > 0$ hay $c^2(1 - b) - b^2 > 0$ $(4)$.

Mặt khác ta thấy $b$ nguyên dương nên $c^2(1 - b) - b^2 < 0$ $(5)$. $(4)$ và $(5)$ mâu thuẫn. Vậy giả thiết $b < c$ là sai tức ta phải có $b \ge c$. Chứng minh một cách hoàn toàn tương tự ta cũng có $a \ge c$.

**Nhận xét.**
1. Có rất ít bạn giải theo cách 1.
2. Đa số các bạn giải theo cách 2. Nhưng có nhiều bạn đã phạm sai lầm trong cách chứng minh bằng phản chứng: xuất phát từ giả thiết ngược lại $a < c$ và $b < c$ dẫn đến mâu thuẫn đã vội vã kết luận. Vậy phải có $a \ge c$ và $b \ge c$.
3. *Các bạn có lời giải đúng (tiêu biểu):* Chu Tiến Dũng (Sơn La), Lê Thanh Tâm (Phú Thọ), Phùng Thanh Quang, Tạ Hồng Quảng, Nguyễn Thanh Hải (Vĩnh Phúc), Đỗ Thị Thanh Hồng (Hà Tây), Nguyễn Trọng Đại, Đinh Thanh Tú, Nguyễn Hiền Phương Nam (Hà Nội), Nguyễn Diệu Ly, Nguyễn Ngọc Bảo, Đỗ Ngọc Kiên (Hải Phòng), Phạm Thành Trung (Hải Dương), Phùng Văn Thắng, Hoàng Văn Giang (Nam Định), Trịnh Ngọc Linh, Đặng Duy Hưng (Ninh Bình), Nguyễn Đức Tài, Lưu Đức Thi, Mai Văn Hà, Hà Xuân Giáp, Bùi Ngọc Hân, Chu Thanh Hà (Thanh Hóa), Quan Minh Vương (Nghệ An), Nguyễn Hoa Cương (Khánh Hòa), Nguyễn Văn Huấn, Trần Minh Tùng (Đồng Tháp).

*TỐ NGUYÊN*

---

### Bài T2/258

> **Đề bài.** Tìm các nghiệm nguyên dương của hệ phương trình
> $$\begin{cases} x + y = z & (1) \\ x^3 + y^3 = z^2 & (2) \end{cases}$$

**Lời giải.** Ta có $(2) \iff (x+y)(x^2 - xy + y^2) = z^2$.

Kết hợp với $(1)$ và lưu ý $x, y$ dương ta có:
$$x^2 - xy + y^2 = x + y \iff y^2 - y(x+1) + x^2 - x = 0. \qquad (3)$$

Từ $(3)$ ta thấy $y$ tồn tại $\iff \Delta_y \ge 0 \iff 3(x-1)^2 \le 4$.

Vì $x$ nguyên dương nên $x = 1$ hoặc $x = 2$.
- Nếu $x = 1$ thay vào $(3)$ ta có: $y^2 - 2y = 0 \implies y = 2$ (vì $y$ dương) và dẫn đến $z = 3$.
- Nếu $x = 2$ thay vào $(3)$ ta có: $y^2 - 3y + 2 = 0 \iff y = 1$ hoặc $y = 2$. Với $y = 1$ thì $z = 3$; với $y = 2$ thì $z = 4$.

Tóm lại, hệ có 3 nghiệm: $(x; y; z) \in \{(1; 2; 3); (2; 1; 3); (2; 2; 4)\}$.

**Nhận xét.** Rất nhiều bạn tham gia giải bài này theo nhiều cách khá cầu kì, phức tạp. Một số bạn nhầm lẫn nên thừa nghiệm, thậm chí chứng minh hệ không có nghiệm nguyên dương. Bạn Lê Văn Hiếu, 9D, THCS Hoàng Quý, Hoằng Hóa, Thanh Hóa có lưu ý đúng: *"Bài toán trên chỉ là biến dạng của bài toán: tìm $x, y$ nguyên dương thỏa mãn phương trình $(3)$, rất quen thuộc!"*

*Các bạn có cách giải gọn và chính xác (tiêu biểu):* Phạm Hồng Kiên, Nguyễn Hải Tùng (Hải Phòng), Nguyễn Hoài Anh (Hà Nội), Võ Trần Thành (Quảng Bình), Nguyễn Văn (Thừa Thiên – Huế), Nguyễn Cao Thắng (Vĩnh Phúc), Đậu Tuấn Anh (Nghệ An), Đào Duy Bình (Tây Ninh), Trần Vĩnh Hưng (TP Hồ Chí Minh), Huỳnh Tấn Trung (Phú Yên), Nguyễn Việt Hùng (Yên Bái), Trần Nhật Sinh (Hà Tĩnh), Nguyễn Thanh Hoàn (Hải Dương), Nguyễn Minh Thùy Linh (Gia Lai), Trần Trung Duy, Nguyễn Hoàng Niệt (Khánh Hòa), Nguyễn Thị Thảo Nguyên (Lâm Đồng), Nguyễn Hải Long (Vĩnh Long), Lê Anh Tuấn (Đà Nẵng), Đỗ Quang Khánh (Quảng Ninh), Lương Ngọc Giáp, Mai Hải Lộc (Thanh Hóa)...

*LÊ THỐNG NHẤT*

---

### Bài T3/258

> **Đề bài.** Cho các số thực $x, y, z$ thỏa mãn $x^2 + 2y^2 + 2x^2 z^2 + y^2 z^2 + 3x^2 y^2 z^2 = 9$. Hãy tìm giá trị nhỏ nhất của tích $xyz$.

**Lời giải.**

*Cách 1.* Ta có:
$$x^2 + 2y^2 + 2x^2 z^2 + y^2 z^2 + 3x^2 y^2 z^2 = 9$$
$$\iff (x^2 + 2xyz + y^2 z^2) + 2(y^2 + 2xyz + x^2 z^2) + 3\left((xyz)^2 - 2xyz + 1\right) = 12$$
$$\iff (x + yz)^2 + 2(y + xz)^2 + 3(xyz - 1)^2 = 12$$
$$\implies 3(xyz - 1)^2 \le 12 \implies (xyz - 1)^2 \le 4$$
$$\implies -2 \le xyz - 1 \le 2 \implies -1 \le xyz \le 3.$$

Xét dấu bằng $xyz = -1$:
$$xyz = -1 \iff \begin{cases} x + yz = 0 \\ y + xz = 0 \\ xyz = -1 \end{cases} \iff (x, y, z) \in \{(1, -1, 1), (1, 1, -1), (-1, 1, 1)\}.$$

Vậy $xyz$ có giá trị nhỏ nhất là $-1$.

*Cách 2* *(của bạn Nguyễn Minh Khánh, lớp 9, Lương Thế Vinh, Duy Xuyên, Quảng Nam và một số bạn khác).* Ta có:
$$\begin{aligned}
x^2 + 2y^2 + 2x^2 z^2 + y^2 z^2 + 3x^2 y^2 z^2 &= x^2 + y^2 + y^2 + x^2 z^2 + x^2 z^2 + y^2 z^2 + x^2 y^2 z^2 + x^2 y^2 z^2 + x^2 y^2 z^2 \\
&\ge 9\sqrt[9]{x^{12} y^{12} z^{12}}.
\end{aligned}$$

Vậy $9 \ge 9\sqrt[9]{x^{12} y^{12} z^{12}} \implies |xyz| \le 1 \implies -1 \le xyz \le 1$.

Ta thấy $xyz = -1$ chẳng hạn khi $x = -1, y = z = 1$. Vậy giá trị nhỏ nhất của $xyz$ là $-1$.

**Nhận xét.**
1. Từ cách giải 2 suy ra ngay rằng giá trị lớn nhất của $xyz$ là $1$, đạt được chẳng hạn khi $x = y = z = 1$. Ở cách giải 1 dễ ngộ nhận rằng giá trị lớn nhất của $xyz$ là $3$. Tuy nhiên $xyz$ không bao giờ bằng $3$ vì hệ $\begin{cases} x + yz = 0 \\ y + xz = 0 \\ xyz = 3 \end{cases}$ vô nghiệm. Muốn tìm giá trị lớn nhất của $xyz$ theo cách 1, ta biến đổi vế trái như sau:
$$x^2 + 2y^2 + 2x^2 z^2 + y^2 z^2 + 3x^2 y^2 z^2 = (x - yz)^2 + 2(y - xz)^2 + 3(xyz + 1)^2 = 12 \implies xyz + 1 \le 2 \implies xyz \le 1.$$
2. Cách giải đơn giản nhất, cho phép tìm luôn một lúc cả max và min của $xyz$ mà không cần dùng đến bất đẳng thức Côsi cho nhiều số thuộc về bạn **Bùi Thu Hà**, 9B, PT năng khiếu Trần Phú, Hải Phòng:
   Đặt $A = xyz$. Nếu $A^2 > 1$ thì
   $$9 = x^2 + \frac{A^2}{x^2} + 2y^2 + \frac{2A^2}{y^2} + 3A^2 > \left(x^2 + \frac{1}{x^2}\right) + 2\left(y^2 + \frac{1}{y^2}\right) + 3 \ge 2 + 2\cdot 2 + 3 = 9$$
   (vô lí). Vậy $A^2 \le 1 \implies -1 \le A \le 1$. $A = -1$ khi chẳng hạn $x = 1, y = z = -1$; $A = 1$ khi chẳng hạn $x = y = z = 1$.
3. *Các bạn có lời giải tốt (tiêu biểu):* Trần Tuấn Dũng, Cao Việt Dũng (Vĩnh Phúc), Trần Quang (Đắc Lắc), Lê Anh Vũ (Đà Nẵng), Hoàng Thanh Tùng (Hải Phòng), Nguyễn Tôn Bảo (Khánh Hòa), Đoàn Duy Hào (Phú Thọ), Vũ Xuân Ngọc Tú (Đồng Nai), Trương Bảo Nam (Bắc Ninh), Lê Thanh Loan (Quảng Ninh), Phan Thị Thủy (Hà Tĩnh), Lưu Đức Thi (Thanh Hóa), Đinh Thanh Hiện (Nam Định).

*ĐẶNG HÙNG THẮNG*

---

### Bài T4/258

> **Đề bài.** Cho đoạn thẳng $AB$ và điểm $D$ nằm giữa $A$ và $B$. Xét đường tròn tiếp xúc với đoạn thẳng $AB$ tại điểm $D$. Trên tiếp tuyến $AE$ (tiếp điểm $E$ khác $D$) của đường tròn lấy điểm $M$ đối xứng với điểm $A$ qua điểm $E$. Trên tiếp tuyến $BF$ (tiếp điểm $F$ khác $D$) của đường tròn lấy điểm $N$ đối xứng với điểm $B$ qua điểm $F$. Đường thẳng $EF$ cắt $AN$ ở $K$ và cắt $BM$ ở $H$. Chứng minh rằng tam giác $DKH$ là tam giác cân. Hãy xác định tâm của đường tròn để $DKH$ là tam giác đều.

**Lời giải.** Gọi $C$ là giao điểm của hai tia $AE$ và $BF$ (nếu $AE \parallel BF$ thì không tạo thành $\triangle DKH$ nên không xét).

Từ $M$ kẻ $MP \parallel EF$ và cắt tia $BN$ ở $P$. Do $\angle MEF = \angle PFE$ nên $ME = PF$. Theo định lí Talét thì:
$$\frac{MH}{HB} = \frac{PF}{FB} = \frac{ME}{DB} = \frac{AD}{DB} \implies DH \parallel AM \implies \angle DHE = \angle MEH. \qquad (1)$$

Tương tự có $DK \parallel BN \implies \angle DKF = \angle NFK$. $(2)$

Từ $(1)$, $(2)$ suy ra $\angle DKH = \angle DHK$ nên $\triangle DKH$ là tam giác cân ở đỉnh $D$. Tâm $O$ của đường tròn tiếp xúc với $AB$ tại $D$ phải nằm trên đường thẳng $DO \perp AB$ tại $D$ $(3)$.

$$\triangle DKH \text{ là tam giác đều} \iff \angle KDH = \angle ECF = 60^\circ \iff \angle EOF = 120^\circ. \qquad (4)$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/262/figures/t4-258-hinh1.svg' | relative_url }}" alt="Hình 1 Bài T4/258: đoạn OD không cắt EF">
  <figcaption>Hình 1 (Bài T4/258): Đoạn thẳng $OD$ không cắt $EF$ ($\angle AOB = 120^\circ$)</figcaption>
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/262/figures/t4-258-hinh2.svg' | relative_url }}" alt="Hình 2 Bài T4/258: đoạn OD cắt EF">
  <figcaption>Hình 2 (Bài T4/258): Đoạn thẳng $OD$ cắt $EF$ ($\angle AOB = 60^\circ$)</figcaption>
</figure>

Khi đoạn thẳng $OD$ không cắt $EF$ thì từ $(4)$ suy ra $\angle AOB = 120^\circ$ $(5)$ (hình 1). Khi đoạn thẳng $OD$ cắt $EF$ thì từ $(4)$ suy ra $\angle AOB = 60^\circ$ $(6)$ (hình 2). Từ $(3)$, $(5)$, $(6)$ kết luận được: Để $\triangle DKH$ là tam giác đều thì tâm $O$ của đường tròn phải là giao điểm của đường thẳng $DO \perp AB$ tại điểm $D$ và các cung tròn nhìn $AB$ dưới góc $60^\circ$ hoặc $120^\circ$.

**Nhận xét.**
1. Những sai sót mắc phải khi giải bài này:
   - Khi xét điều kiện để $\triangle DKH$ là tam giác đều, khoảng $1/3$ các bạn chỉ nêu được tâm $O$ nằm trên cung chứa góc $120^\circ$ có hai đầu là $A, B$ mà không nói đến $O$ phải thuộc đường thẳng vuông góc với $AB$ tại điểm $D$ đã cho.
   - Không có bạn nào chú ý về 2 trường hợp như hình 1 và hình 2 mà chỉ vẽ và kết luận được 1 trường hợp.
   - Một số ít ngộ nhận rằng $\triangle DKH$ đều chỉ khi $\triangle ABC$ là đều.
2. Chỉ có 1 bạn **Trần Quốc Việt** 9A, THCS Giao Thủy, Nam Định trả lời đúng về điều kiện để $\triangle DKH$ là đều, bằng cách tính được 2 giá trị của $OD$. *Các bạn giải khá gọn (tiêu biểu):* Vũ Chí Công (Phú Thọ), Nguyễn Hoàng Gia, Hoàng Xuân Quang, Kim Đình Thái, Nguyễn Văn Giáp (Vĩnh Phúc), Chu Tiến Dũng (Sơn La), Nguyễn Hoàng Thạch (Hà Nội), Hoàng Văn Giang, Đinh Thanh Hiện (Nam Định), Ngô Xuân Bách, Nguyễn Tuấn Dương (Hải Dương), Nguyễn Kim Thanh, Vũ Hoàng Hiệp (Hải Phòng), Mai Văn Hà, Bùi Ngọc Hân (Thanh Hóa), Nguyễn Thị Hiền (Nghệ An), Hoàng Anh, Phan Thanh Hương (Quảng Bình).

*VIỆT HẢI*

---

### Bài T5/258

> **Đề bài.** Cho đoạn thẳng $AC$ cố định với trung điểm $K$; hai điểm $B, D$ di động luôn luôn đối xứng với nhau qua $K$. Đường phân giác của góc $BCD$ cắt các đường thẳng $AB, AD$ lần lượt tại $I, J$. Gọi $M$ là giao điểm thứ hai (khác $A$) của các đường tròn ngoại tiếp tam giác $ABD, AIJ$. Chứng minh rằng $M$ luôn luôn nằm trên một đường tròn cố định.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/262/figures/t5-258.svg' | relative_url }}" alt="Hình vẽ Bài T5/258">
  <figcaption>Hình vẽ Bài T5/258</figcaption>
</figure>

**Lời giải.** Gọi $K$ là giao của $AC$ và $BD$, $O$ và $O'$ lần lượt là tâm của hai đường tròn ngoại tiếp tam giác $AIJ$ và $ABD$. Trước hết ta chứng minh $AOBD$ là tứ giác nội tiếp. Thật vậy, gọi $E$ và $F$ là hình chiếu của $O$ trên $AB$ và $AD$ ta có $\triangle FDO = \triangle EBO$ (c.g.c) do $OF = OE$, $FD = EB$ (vì tam giác $AIJ$ cân tại $A$ do $\angle AJI = \angle AIJ = \frac{\angle BCD}{2}$) nên ta có $\angle ADO = \angle ABO$ và $OD = OB$. Do $\angle ADO = \angle ABO$ nên tứ giác $AOBD$ là tứ giác nội tiếp. Vì $O$ nằm trên $(O')$ và $OD = OB$ nên $OO' \perp BD$ và do đó $OO'$ đi qua điểm giữa $K$ của $BD$. Vì $AM$ là dây chung cho nên $OO'$ là trung trực của $AM$, ta có $AK = KM$. Vậy $M$ luôn nằm trên đường tròn tâm $K$ bán kính $KA$.

**Nhận xét.** Nhiều bạn giải đúng bài toán này; những bạn trình bày ngắn gọn và rõ ràng (tiêu biểu): Nguyễn Văn Huấn (Đồng Tháp), Đặng Thanh Tuấn, Đỗ Thị Thanh Hồng, Trịnh Xuân Tuấn (Hà Tây), Nguyễn Hoài Anh, Phạm Bảo Trung, Nguyễn Hoàng Thạch (Hà Nội), Phạm Đức Hiệp, Phạm Gia Vinh Anh, Vũ Hoàng Hiệp, Đỗ Ngọc Kiên (Hải Phòng), Hoàng Xuân Quang (Vĩnh Phúc), Hà Xuân Giáp, Mai Văn Hà, Đỗ Mạnh Cường, Bùi Ngọc Hân (Thanh Hóa), Đỗ Ngọc Quỳnh, Nguyễn Tuấn Dương, Ngô Xuân Bách, Lê Hải Yến, Nguyễn Thanh Nam, Phạm Mạnh Tuấn (Hải Dương), Phùng Văn Thắng, Trần Thanh Tùng, Hoàng Văn Giang (Nam Định), Đinh Quang Thắng (Quảng Bình), Trần Thu Huế (Yên Bái), Nguyễn Đình Hòa (Phú Thọ), Trần Quang (Đắc Lắc).

*VŨ ĐÌNH HÒA*

---

## Các lớp THPT

### Bài T6/258

> **Đề bài.** Dãy số không âm $a_0, a_1, a_2, \dots$ thỏa mãn:
> $$a_{m+n} + a_{m-n} = \frac{1}{2}(a_{2m} + a_{2n})$$
> với mọi cặp chỉ số $m, n$ mà $m \ge n$. Tính $a_{1998}$ biết $a_1 = 1$.

**Lời giải.** Cho $m = n = 0$ ta được $a_0 = 0$. Hơn nữa, với $m = 1, n = 0$ và $m = n = 1$ ta có:
$$a_1 + a_1 = \frac{1}{2}(a_2 + a_0).$$

Từ đó suy ra $a_2 = 4$. Ta chứng minh $a_n = n^2$ bằng quy nạp. Thật vậy, khẳng định trên đúng với $n = 0, 1, 2$. Giả sử $a_n = n^2$ với $n = 0, 1, 2, \dots, k$. Cho $m = k$ và $n = 0$ ta được:
$$a_k + a_k = \frac{1}{2}(a_{2k} + a_0).$$
Suy ra $a_{2k} = 4a_k = 4k^2$.

Cho $m = k, n = 1$ ta được:
$$a_{k+1} + a_{k-1} = \frac{1}{2}(a_{2k} + a_2).$$

Từ đó suy ra:
$$a_{k+1} = \frac{1}{2}a_{2k} + 2 - a_{k-1} = 2k^2 + 2 - k^2 + 2k - 1 = k^2 + 2k + 1 = (k+1)^2.$$

Vậy $a_n = n^2$, $\forall n = 0, 1, 2, \dots$ Do đó ta có $a_{1998} = 1998^2$.

**Nhận xét.** Rất đông các bạn học sinh THPT và THCS trên cả nước gửi lời giải tốt (tiêu biểu): Nguyễn Đức Tùng, Ngụy Đức Thuận, Trần Minh Tùng (Đồng Tháp), Nguyễn Đình Hòa, Vũ Tuấn Tài, Vũ Chí Công (Phú Thọ), Hoàng Văn Giang, Nguyễn Hải Tùng, Trần Quang Đức, Trần Anh Tuấn, Ngô Minh Đức, Phùng Văn Thuận, Trần Quốc Việt (Nam Định), Nguyễn Văn Bình, Nguyễn Thanh Xuân, Tưởng Bình Minh (Quảng Bình), Tạ Quốc Hưng, Nguyễn Thị Hồng Hạnh, Đặng Ngọc Châu, Trần Quang (Đắc Lắc), Trần Trung, Tạ Hoàng Hải, Nguyễn Đức Thịnh, Nguyễn Ngọc Cường, Nguyễn Thị Thảo (Bắc Ninh), Nguyễn Tường Việt, Đinh Thị Hương, Lương Quang Anh, Khương Anh Tuấn, Nguyễn Thị Lan (Hà Tây), Ngô Quang Thắng, Trần Việt Anh, Hoàng Minh Phụng, Dương Mai Phương (Quảng Trị), Trương Xuân Chiến, Phan Lệ Hằng, Lê Anh Ngọc, Lê Tâm (Hà Tĩnh), Đinh Thị Thúy Vinh, Ngụy Lê Giang, Nguyễn Công Thành, Đinh Thanh Thường, Lê Bá Dũng, Nguyễn Hoàng Lân, Phan Trọng Tòng (Nghệ An), Nguyễn Việt Tùng, Trần Tất Đạt, Hoàng Tùng, Lê Minh Tuấn, Vũ Thái Sơn, Ngô Quốc Anh, Đỗ Phương Thảo, Lê Đức Nguyên, Nguyễn Mạnh Thắng, Nguyễn Cảnh Toàn, Nguyễn Chi Mai, Đỗ Tuyết Nhung, Lê Hải Bình, Vũ Anh Tuấn, Nguyễn Hải Quang, Ngô Mạnh Hùng, Phạm Bảo Trung, Nguyễn Hoàng Thạch (Hà Nội).

*NGUYỄN VĂN MẬU*

---

### Bài T7/258

> **Đề bài.** Tìm tất cả các hàm số $f(x)$ thỏa mãn đồng thời các điều kiện sau đây:
> a) $f(x)$ xác định và liên tục trên $\mathbb{R}$,
> b) Với mỗi bộ số gồm $1997$ giá trị $x_1, x_2, x_3, \dots, x_{1997}$ mà $x_1 < x_2 < x_3 < \dots < x_{1997}$ luôn xảy ra:
> $$f(x_{999}) \ge \frac{1}{1996}\left(f(x_1) + f(x_2) + \dots + f(x_{998}) + f(x_{1000}) + f(x_{1001}) + \dots + f(x_{1997})\right), \qquad (1)$$
> c) $f(x) > 0$ với mọi $x \in \mathbb{Z}$ và $f(1997) = \log_{1998} 1997$.

*(Lưu ý: trong bản in có lỗi sắp chữ $f(x_{1999})$ ở vế trái, đúng là $f(x_{999})$ — số hạng chính giữa.)*

**Lời giải.** Giả sử $f(x)$ là hàm số thỏa mãn hai điều kiện a) và b), chúng ta sẽ chứng minh rằng $f(x) = \text{const}$.

Do đó chỉ có duy nhất một hàm số $f(x)$ thỏa mãn các điều kiện a), b) và c) là hàm số
$$f(x) = \log_{1998} 1997.$$

Thật vậy, nếu $a < b$ là hai số thực tùy ý, xét các bộ số
$$a = x_1 < x_2 < x_3 < \dots < x_{1997} = b.$$

Cho $x_{998} \to a$, $x_{999} \to b$, do $f(x)$ là hàm số liên tục, từ $(1)$ chuyển qua giới hạn ta có:
$$f(b) \ge \frac{f(a) + f(b)}{2}.$$
Suy ra $f(b) \ge f(a)$.

Nhưng nếu cho $x_{999} \to a$, $x_{1000} \to b$ ta lại có:
$$f(a) \ge \frac{f(a) + f(b)}{2}.$$
Suy ra $f(a) \ge f(b)$.

Bởi vậy $f(a) = f(b)$ (đpcm).

**Nhận xét.**
1. Hầu hết các bạn tham gia giải bài toán này nhận xét rằng: điều kiện c) thực tế là thừa (chỉ cần $f(1997) = \log_{1998} 1997$, không cần $f(x) > 0\ \forall x \in \mathbb{Z}$).
2. *Các bạn có lời giải tốt (tiêu biểu):* Vũ Anh Hải (Hà Giang), Nguyễn Mạnh Thắng, Đinh Trung Hiếu, Đỗ Tuyết Nhung (Hà Nội), Lương Quang Anh (Hà Tây), Trịnh Quốc Khánh, Nguyễn Trung Lập, Vũ Văn Phong, Đỗ Trung Kiên, Nguyễn Duy Tân, Cao Thế Thụ (Vĩnh Phúc), Phạm Ngọc Lợi, Trần Quang Đại, Phạm Hồng Quân (Hải Dương), Đinh Thanh Thường (Nghệ An), Trần Việt Anh, Võ Duy (Quảng Trị), Huỳnh Công Phước, Trần Hoàng Đức Chính (Thừa Thiên – Huế), Trần Đình Nguyên (TP Hồ Chí Minh), Trần Tuấn Anh (Khánh Hòa), Bùi Minh Khoa (Trà Vinh), Lương Anh Hùng (Bà Rịa – Vũng Tàu).

*NGUYỄN MINH ĐỨC*

---

### Bài T8/258

> **Đề bài.** Cho tam giác $ABC$. Chứng minh rằng điều kiện cần và đủ để trên cạnh $BC$ tồn tại một điểm $D$ sao cho $AD = BC$ là:
> $$\sin A \ge \sin B \sin C. \qquad (*)$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/262/figures/t8-258.svg' | relative_url }}" alt="Hình vẽ Bài T8/258">
  <figcaption>Hình vẽ Bài T8/258</figcaption>
</figure>

**Lời giải.** Kẻ đường cao $AH$ và kí hiệu diện tích, độ dài các cạnh và chiều cao của tam giác $ABC$ như sau: $S(ABC) = S$, $BC = a$, $CA = b$, $AB = c$, $AH = h_a$. Ta có các hệ thức sau (dù cho $B$ hoặc $C$ tù hay nhọn):
$$h_a = c \sin B = b \sin C.$$

Giả sử $D$ là một điểm trên đường thẳng $BC$ thế thì $AH \le AD$.

Từ đó suy ra: $D$ thuộc đường thẳng $BC$ và
$$AD = BC \iff a \ge h_a \iff ah_a \ge h_a^2 \iff bc \sin A \ge bc \sin B \sin C \iff \sin A \ge \sin B \sin C. \quad (*)$$

Ta được điều kiện $(*)$, đpcm.

Như vậy điều kiện $(*)$ là cần và đủ để $AD = BC$ với $D$ thuộc *đường thẳng* $BC$.

**Kết luận:** $(*)$ chỉ là điều kiện cần, không phải là điều kiện đủ để điểm $D$ thỏa mãn yêu cầu bài toán đặt ra. Ta cần bổ sung để đi đến kết luận sau:
$$\begin{cases} D \in [BC] \\ AD = BC \end{cases} \iff \begin{cases} \sin A \ge \sin B \sin C \\ \min(b, c) \le a \le \max(b, c) \end{cases}$$

**Nhận xét.** Bài toán trên đây thuộc loại dễ và tòa soạn nhận được gần 400 lời giải của các bạn, trong đó có khá đông các bạn đang học PTCS. Trên 50% các bạn đã chỉ ra sơ suất của tác giả đề toán: $(*)$ chỉ là điều kiện cần nhưng không đủ. Tuy nhiên, khi bổ sung điều kiện đủ thì nhiều bạn không chú ý đến $AD \ge \min(AB, AC)$, hoặc có đưa ra phản thí dụ đúng nhưng không chỉ rõ phải bổ sung điều kiện gì để trở thành điều kiện cần và đủ của sự tồn tại điểm $D$ thỏa mãn bài toán đặt ra.

*NGUYỄN ĐĂNG PHÁT*

---

### Bài T9/258

> **Đề bài.** Cho tam giác $ABC$, trọng tâm $G$ nằm trong đường tròn nội tiếp $(I)$. Chứng minh rằng:
> $$\max\{a^2, b^2, c^2\} < 4\min\{bc, ca, ab\}.$$

**Lời giải.**

*Cách 1* *(của bạn Hồng Phương Đông, 12T, PTTH Lam Sơn, Thanh Hóa).* Không mất tính tổng quát giả sử $a \ge b \ge c$. Ta phải chứng minh $a^2 < 4bc$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/262/figures/t9-258-hinh1.svg' | relative_url }}" alt="Hình 1 Bài T9/258">
  <figcaption>Hình 1 (Bài T9/258, Cách 1)</figcaption>
</figure>

Gọi $M$ là trung điểm của $BC$, $G$ là trọng tâm tam giác $ABC$. $AM$ cắt $(I)$ tại $N, P$ (hình 1). $T$ là tiếp điểm của $(I)$ và $BC$. Ta có:
$$MT^2 = MN \cdot MP \quad (\text{hệ thức lượng trong đường tròn})$$
và $MN \cdot MP < MG \cdot MA$ (vì $G$ nằm trong $(I)$).

Suy ra:
$$MT^2 < MG \cdot MA \implies MT^2 < \frac{1}{3} MA^2.$$

Ta có:
$$MT = |BM - BT| = \left|\frac{a}{2} - \frac{c + a - b}{2}\right| = \frac{b - c}{2}$$
và
$$MA^2 = \frac{2(b^2 + c^2) - a^2}{4}.$$

Suy ra:
$$\frac{(b - c)^2}{4} < \frac{1}{3} \cdot \frac{2(b^2 + c^2) - a^2}{4} \implies a^2 < 2(b^2 + c^2) - 3(b - c)^2 \implies a^2 < 4bc - (b - c)^2 \implies a^2 < 4bc \quad (\text{đpcm}).$$

*Cách 2* *(của bạn Vũ Văn Phong, $11A_1$, PTTH chuyên Vĩnh Phúc, Vĩnh Phúc).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/262/figures/t9-258-hinh2.svg' | relative_url }}" alt="Hình 2 Bài T9/258">
  <figcaption>Hình 2 (Bài T9/258, Cách 2)</figcaption>
</figure>

Giả sử $(I)$ tiếp xúc với $BC, CA, AB$ tại $T, U, V$ ta có:
$$AU = p - a; \qquad BV = p - b; \qquad CT = p - c.$$

Vì $G$ là trọng tâm tam giác $ABC$ nên theo công thức Lepnit ta có:
$$IA^2 + IB^2 + IC^2 = 3IG^2 + GA^2 + GB^2 + GC^2 \implies IA^2 + IB^2 + IC^2 < 3r^2 + GA^2 + GB^2 + GC^2 \quad (\text{vì } G \text{ nằm trong } (I))$$
$$\implies r^2 + (p-a)^2 + r^2 + (p-b)^2 + r^2 + (p-c)^2 < 3r^2 + \frac{a^2 + b^2 + c^2}{3} \quad (\text{Định lí Pitago})$$
$$\implies (p-a)^2 + (p-b)^2 + (p-c)^2 < \frac{a^2 + b^2 + c^2}{3} \implies 5(a^2 + b^2 + c^2) < 6(bc + ca + ab). \qquad (*)$$

Không mất tính tổng quát, giả sử $a \ge b \ge c$. Từ $(*)$ suy ra:
$$3[a - (b+c)]^2 + 2(b-c)^2 < 2(4bc - a^2)$$
(vì $a < b+c$ nên vế trái dương), suy ra $4bc - a^2 > 0 \implies a^2 < 4bc$.

Suy ra: $\max\{a^2, b^2, c^2\} < 4\min\{bc, ca, ab\}$.

**Nhận xét.**
1. Có 95 bạn tham gia giải bài này, 2 bạn giải sai. Một số bạn giải quá dài.
2. *Các bạn có lời giải tốt:* Đỗ Duy Sơn, Hàn Ngọc Sơn (Thanh Hóa), Trần Quang Đại (Hải Dương), Phạm Ngọc Lợi, Hoàng Tùng, Trần Tất Đạt (Hà Nội), Nguyễn Trung Lập (Vĩnh Phúc), Mai Hàn Giang (Quảng Ngãi), Nguyễn Anh Dũng (TP Hồ Chí Minh).
3. Các bạn **Tô Minh Hoàng** (10T, PTTH Năng khiếu Hải Dương) và **Nguyễn Duy Tân** ($12A_1$, PTTH năng khiếu Vĩnh Phúc) đã chỉ ra rằng trong bất đẳng thức trên không thể thay số $4$ bởi một số nhỏ hơn.

*NGUYỄN MINH HÀ*

---

### Bài T10/258

> **Đề bài.** Cho $\alpha \in \left(0; \dfrac{\pi}{2}\right)$. Đặt
> $$n = \left[\frac{2}{\sin^2\dfrac{\alpha}{2} \cos\dfrac{\alpha}{2}}\right] + 1.$$
> Hỏi trong không gian có thể dựng được hay không $n$ đường thẳng cùng đi qua một điểm và góc giữa hai đường thẳng bất kì trong chúng không nhỏ hơn $\alpha$? Vì sao?

**Lời giải.** Giả sử qua điểm $O$ trong không gian ta dựng được $n$ đường thẳng thỏa mãn yêu cầu đề bài.

Lấy $O$ làm tâm, dựng hình cầu bán kính $1$. Lấy mỗi đường thẳng trong số $n$ đường thẳng nói trên làm trục dựng hình nón xoay đỉnh $O$, đường sinh có độ dài $1$ và góc ở đỉnh bằng $\alpha$. Khi đó ta sẽ có $2n$ hình nón đôi một không có điểm chung trong (do góc giữa 2 trục của 2 hình nón bất kì $\ge \alpha$) và mỗi hình nón đều nằm trọn vẹn trong hình cầu. Suy ra thể tích hình cầu lớn hơn $2n$ lần thể tích một hình nón:
$$\frac{4}{3}\pi > 2n \cdot \frac{1}{3}\pi \sin^2\frac{\alpha}{2}\cos\frac{\alpha}{2} \iff n < \frac{2}{\sin^2\dfrac{\alpha}{2}\cos\dfrac{\alpha}{2}},$$
hay
$$\left[\frac{2}{\sin^2\dfrac{\alpha}{2}\cos\dfrac{\alpha}{2}}\right] + 1 < \frac{2}{\sin^2\dfrac{\alpha}{2}\cos\dfrac{\alpha}{2}}.$$

Mâu thuẫn vừa nhận được cho thấy giả sử ban đầu là sai. Vậy không thể dựng được $n$ đường thẳng thỏa mãn yêu cầu đề bài.

**Nhận xét.**
1. Có ít bạn gửi tới Tòa soạn lời giải cho bài toán. *Các bạn có lời giải đúng* (tuy nhiên, lời giải của một số bạn chưa chính xác do cho rằng hai hình nón bất kì đều có điểm chung duy nhất là $O$): Hoàng Thanh Lâm, Trần Đình Nguyên (TP Hồ Chí Minh), Hoàng Tùng, Đinh Trung Hiếu (Hà Nội), Trần Quang Đại (Hải Dương), Nguyễn Sơn Hà (Ninh Bình), Nguyễn Văn Thắng (Thái Nguyên), Trịnh Quốc Khánh, Nguyễn Trung Lập, Vũ Văn Phong, Phạm Hoàng Hà, Phạm Danh Tuyên, Cao Thế Thụ, Đỗ Trung Kiên (Vĩnh Phúc).
2. Có một bạn cho rằng điều kiện $\alpha \in \left(0; \dfrac{\pi}{2}\right)$ $(*)$ là không cần thiết và nên thay $(*)$ bởi điều kiện $\alpha \in (0; \pi)$. Thiết nghĩ khi đọc lại định nghĩa góc giữa hai đường thẳng bạn sẽ thấy điều kiện $(*)$ nhằm tránh cho bài toán rơi vào trường hợp tầm thường.

*NGUYỄN KHẮC MINH*

---

## Các bài Vật lý

### Bài L1/258

> **Đề bài.** Cho mạch điện như hình 1, trong đó $r_1 = r_2 = \dfrac{1}{5}R$; $R_{A_1} = R_{A_2} = \dfrac{1}{20}R$; $E_1 = 5E_2$. Bỏ qua điện trở của dây nối và khóa $K$. Khi $K$ đóng, số chỉ của ampe kế $A_2$ là $1\text{A}$. Xác định số chỉ các ampe kế khi $K$ mở và khi $K$ đóng.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/262/figures/l1-258-hinh1.svg' | relative_url }}" alt="Hình 1 Bài L1/258: sơ đồ mạch điện">
  <figcaption>Hình 1 (Bài L1/258)</figcaption>
</figure>

**Hướng dẫn giải.**

*Khi $K$ đóng:* mạch các dòng điện có chiều như hình 2.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/262/figures/l1-258-hinh2.svg' | relative_url }}" alt="Hình 2 Bài L1/258: chiều các dòng điện khi K đóng">
  <figcaption>Hình 2 (Bài L1/258)</figcaption>
</figure>

Ta có:
$$I_3 = \frac{U_{DB}}{R}; \quad \text{suy ra } I_3 = I_{a_2} \cdot \frac{R_A + R}{R} = \frac{21}{20}\text{A};$$
$$I_2 = I_3 + I_{a_2} = \frac{41}{20}\text{A};$$
$$U_{AB} = I_2(R + r_2) - E_2 + I_{a_2}(R_A + R) \implies U_{AB} = 3{,}51 R - E_2. \qquad (1)$$

Từ đó:
$$I_{a_1} = \frac{U_{AB}}{R + R_A} = \frac{70{,}2}{21} - \frac{20 E_2}{21 R} \qquad (2)$$
$$\implies I_1 = I_2 + I_{a_1} = \frac{2265}{420} - \frac{20 E_2}{21 R}$$
$$\implies U_{AB} = E_1 - I_1(r_1 + R) = 5E_2 - \frac{453 R}{70} + \frac{120}{105}E_2. \qquad (3)$$

Từ $(1)$ và $(3)$ rút ra $\dfrac{E_2}{R} = 2{,}055$ $(4)$. Từ $(4)$ và $(2)$ ta có $I_{a_1} = 1{,}386\text{A}$.

*Khi $K$ mở (hình 1):* Điện trở của các đoạn mạch $ABD$, $AE_2D$ và $ACD$ lần lượt là:
$$R_1 = 2R + r_1 + R_A = \frac{45R}{20}; \qquad R_2 = R + r_2 = \frac{6R}{5}; \qquad R_3 = 2R + R_A = \frac{41R}{20}.$$

Ta có (chú ý đến $(4)$ và biết $E_1 = 5E_2$):
$$U_{AD} = \frac{\dfrac{E_1}{R_1} - \dfrac{E_2}{R_2}}{\dfrac{1}{R_1} + \dfrac{1}{R_2} + \dfrac{1}{R_3}} = 1{,}539\,R.$$

Suy ra:
$$I_{a_1} = \frac{U_{AD}}{R_3} = 0{,}75\text{A} \quad \text{và} \quad I_{a_2} = I_1 = \frac{E_1 - U_{AD}}{R_1} = 3{,}88\text{A}.$$

**Nhận xét.** Không có em nào có lời giải đúng vì không tìm được cách giải tối ưu và nhầm lẫn trong tính toán.

*MAI ANH*

---

### Bài L2/258

> **Đề bài.** Một hệ gồm hai khối lập phương giống nhau, cùng khối lượng $m$, được nối với nhau bằng một sợi dây sao cho một lò xo có khối lượng không đáng kể, có chiều dài tự nhiên $l_0$ và độ cứng $k$, bị nén lại giữa hai khối đó (xem hình vẽ). Hãy xác định:
> a) Độ co ban đầu $\Delta l = l_0 - l$ của lò xo để cho khối lập phương ở dưới được nâng lên khi ta đốt dây.
> b) Độ cao ban đầu được nâng lên của khối tâm của hệ nếu độ co ban đầu $\Delta l = l_0 - l = \dfrac{7mg}{k}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/262/figures/l2-258.svg' | relative_url }}" alt="Hình vẽ Bài L2/258: hai khối lập phương và lò xo">
  <figcaption>Hình vẽ Bài L2/258</figcaption>
</figure>

**Hướng dẫn giải.**

a) Ta hãy đặt vấn đề ngược lại: Tìm độ co ban đầu cực đại của lò xo để cho khối lập phương 2 ở dưới không bị nâng lên khi đốt dây, khi đó chỉ có khối 1 dao động điều hòa. Khi khối 1 nằm ở vị trí cân bằng, độ co của lò xo là $\Delta l_0$, tính theo phương trình:
$$F = k\Delta l_0 = mg \implies \Delta l_0 = \frac{mg}{k}. \qquad (1)$$

Lực đàn hồi của lò xo kéo khối 2 lên sẽ đạt giá trị cực đại khi khối 1 lên tới vị trí biên cao nhất, cách vị trí cân bằng một đoạn $A$, ta có:
$$k(A - \Delta l_0) = mg \implies A = \frac{mg}{k} + \Delta l_0 = \frac{2mg}{k}.$$

Do đó độ co của lò xo đạt cực đại khi khối 1 nằm ở vị trí thấp nhất (biên dưới), nghĩa là $\Delta l = \Delta l_0 + A = \dfrac{3mg}{k}$. Như vậy có nghĩa là nếu $\Delta l \le \dfrac{3mg}{k}$ thì khối 2 không bị nâng lên. Do đó, ngược lại, muốn nâng được khối 2 lên thì độ co ban đầu của lò xo phải thỏa mãn $\Delta l > \dfrac{3mg}{k}$ *(tạp chí ghi $\Delta l \ge \dfrac{3mg}{k}$)*.

b) Ta thấy $\Delta l = \dfrac{7mg}{k} > \dfrac{3mg}{k}$. Như vậy khối 2 sẽ được nâng lên khỏi mặt đất khi ta đốt dây. Để tìm vận tốc của khối 1 khi khối 2 bắt đầu rời khỏi sàn ta áp dụng định luật bảo toàn cơ năng:
$$\frac{k}{2}\left(\frac{7mg}{k}\right)^2 = \frac{k}{2}\left(\frac{mg}{k}\right)^2 + \frac{mv_0^2}{2} + mgh,$$
*(chú ý: tại thời điểm khối 2 bắt đầu rời sàn, lò xo dãn ra một đoạn $\dfrac{mg}{k}$, độ cao khối 1 so với lúc đầu là $h = \dfrac{7mg}{k} + \dfrac{mg}{k} = \dfrac{8mg}{k}$; bản in gốc viết $\dfrac{k}{2}\left(\dfrac{7mg}{k}\right)^2 = \dfrac{k}{2}\left(\dfrac{3mg}{k}\right)^2 + \dfrac{mv_0^2}{2} + mgh$ với $h = \dfrac{7mg}{k} - \dfrac{3mg}{k} = \dfrac{4mg}{k}$, thay vào được $v_0^2 = \dfrac{32mg^2}{k}$).*

Xét chuyển động khối tâm của hệ khi khối 2 rời khỏi sàn, khi đó $v_G = \dfrac{v_0}{2}$. Vì lực đàn hồi là nội lực nên không ảnh hưởng đến chuyển động của khối tâm và khối tâm chuyển động như một chất điểm ném lên thẳng đứng với vận tốc ban đầu bằng $v_G$. Độ cao cực đại mà khối tâm đạt được so với vị trí lúc khối 2 bắt đầu rời khỏi sàn được tính theo công thức:
$$h_G = \frac{v_G^2}{2g} = \frac{v_0^2}{8g} = \frac{4mg}{k}.$$

Như vậy khối tâm được nâng lên một độ cao tổng cộng (kể từ lúc bắt đầu đốt dây):
$$H = \frac{h}{2} + h_G = \frac{6mg}{k}.$$

**Nhận xét.** Không có em nào có đáp số đúng. Một số em có đáp số câu a) đúng và tính được $h_G$, nhưng lại tính $H$ theo công thức $H = h + h_G$ nên kết quả sai.

*MAI ANH*
