---
layout: thtt_article
title: "Nhiều cách giải cho một bài toán — Bài toán 67 & Bài toán 69"
slug: "12-nhieu-cach-giai-cho-mot-bai-toan-67"
section: "Nhiều cách giải cho một bài toán"
author: "Lê Quốc Hán, Lê Mai & Nguyễn Hữu Văn"
issue: 547
month: 1
year: 2023
magazine_pages: "44–45"
lang: vi
permalink: /thtt/547/12-nhieu-cach-giai-cho-mot-bai-toan-67/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/547/photos/sec-nhieu-cach-giai.webp' | relative_url }}" alt="Chuyên mục Nhiều cách giải cho một bài toán">
</figure>

Tìm được nhiều cách giải cho một bài toán rất quan trọng trong việc rèn luyện tư duy lôgic, óc sáng tạo và củng cố các tri thức toán học đã học. Thú vị hơn, nếu cách giải mới đơn giản, ngắn gọn và chỉ cần các kiến thức những lớp đầu cấp THCS. Tuy nhiên, bài viết này muốn nhấn mạnh thêm một hướng khác: Từ cách giải mới vận dụng vào việc đề xuất giải quyết các bài toán tương tự hay tổng quát hơn.

### BÀI TOÁN 67
*Cho góc vuông $xOy$. Trên $Ox$ lấy một điểm $A$ và trên $Oy$ lấy ba điểm $B, C, D$ sao cho $OB = BC = CD = OA$. Chứng minh:*
$$\widehat{ABO} = \widehat{ACO} + \widehat{ADO}.$$

Bài toán này quá quen thuộc, nhưng đọc xong bài viết này, bạn sẽ thấy những thú vị bất ngờ ẩn sau nó.

**Lời giải 1.** *Sử dụng tam giác bằng nhau.*

Gọi $N$ là điểm đối xứng với $A$ qua $O$. Dựng hình vuông $OBMN$ (h.1).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/547/figures/fig-12-h1.svg' | relative_url }}" alt="Hình 1 — Lời giải 1 sử dụng hình vuông OBMN">
  <figcaption>Hình 1</figcaption>
</figure>

Khi đó các tam giác vuông $AMN, CAO, DMB$ bằng nhau nên $AM = DM;\ \widehat{ACO} = \widehat{MDB};\ \widehat{AMN} = \widehat{BMD}$.

Suy ra $\widehat{AMD} = \widehat{BMN} = 90^\circ$. Từ đó tam giác $AMD$ vuông và cân tại $M$ nên:
$$\widehat{ABO} = 45^\circ = \widehat{ADM} = \widehat{BDM} + \widehat{ADO} = \widehat{ACO} + \widehat{ADO}.$$

**Lời giải 2.** *Sử dụng tứ giác nội tiếp.*

Gọi $M$ là điểm đối xứng với $A$ qua $B$ (h.2).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/547/figures/fig-12-h2.svg' | relative_url }}" alt="Hình 2 — Lời giải 2 và 4 với điểm M đối xứng A qua B">
  <figcaption>Hình 2</figcaption>
</figure>

Khi đó tứ giác $AOMC$ là hình bình hành nên $CM \parallel OA \Rightarrow \widehat{MCB} = \widehat{AOB} = 90^\circ$.

Mà $\widehat{MBC} = \widehat{ABO} = 45^\circ$ nên tam giác $BMC$ vuông và cân tại $C$. Lại có tam giác $BMD$ cân tại $M$ có $\widehat{MBC} = 45^\circ \Rightarrow \widehat{MDB} = 45^\circ$. Suy ra $\widehat{AMD} = 90^\circ = \widehat{AOD}$ nên tứ giác $AOMD$ là tứ giác nội tiếp. Do đó $\widehat{AMO} = \widehat{ADO}$. Từ đó:
$$\widehat{ABO} = \widehat{ACO} + \widehat{BAC} = \widehat{ACO} + \widehat{AMO} = \widehat{ACO} + \widehat{ADO}.$$

**Lời giải 3.** *Sử dụng tam giác đồng dạng.*

Vì $\dfrac{BA}{BC} = \sqrt{2} = \dfrac{BD}{BA}$ nên hai tam giác $BAC, BDA$ đồng dạng. Suy ra $\widehat{BAC} = \widehat{BDA}$. Từ đó:
$$\widehat{ABO} = \widehat{ACB} + \widehat{BAC} = \widehat{ACO} + \widehat{ADO}.$$

**Lời giải 4 (h.2).** *Sử dụng lượng giác.*

Không mất tính tổng quát, giả sử $OA = OB = BC = CD = 1$. Đặt $\widehat{ACO} = \alpha,\ \widehat{ADO} = \beta$
$$\Rightarrow \tan\alpha = \frac{1}{2},\ \tan\beta = \frac{1}{3},\ 0 < \alpha, \beta < 45^\circ$$
$$\Rightarrow \tan(\alpha + \beta) = \frac{\tan\alpha + \tan\beta}{1 - \tan\alpha \cdot \tan\beta} = \frac{\frac{1}{2} + \frac{1}{3}}{1 - \frac{1}{2} \cdot \frac{1}{3}} = 1 = \tan 45^\circ = \tan\widehat{ABO}.$$

Do đó $\alpha + \beta = 45^\circ$. Từ đó $\widehat{ABO} = \widehat{ACO} + \widehat{ADO}$.

---

Ta nêu lên một số bài toán tương tự. Không mất tổng quát, ta cho $OA$ bằng $1$ đơn vị độ dài.

#### Bài toán 67.1
*Cho góc $\widehat{xOy} = 60^\circ$. Trên $Ox$ lấy một điểm $A$ sao cho $OA = 1$ và trên $Oy$ lấy các điểm $B, C, D$ sao cho $OB = 1,\ OC = a,\ OD = b$ ($1 < a < b$). Tìm hệ thức liên hệ giữa $a$ và $b$ sao cho $\widehat{ABO} = \widehat{ACO} + \widehat{ADO}$.*

**Lời giải.** Vì $\widehat{ABO} = \widehat{ACO} + \widehat{BAC}$ nên $\widehat{ABO} = \widehat{ACO} + \widehat{ADO} \iff \widehat{BAC} = \widehat{ADB}$ (h.3).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/547/figures/fig-12-h3.svg' | relative_url }}" alt="Hình 3 — Góc xOy = 60 độ với OA = OB = 1">
  <figcaption>Hình 3</figcaption>
</figure>

Muốn vậy, hai tam giác $BAC, BDA$ phải đồng dạng, nghĩa là:
$$\frac{BC}{BA} = \frac{BA}{BD} \iff \frac{a - 1}{1} = \frac{1}{b - 1} \iff (a - 1)(b - 1) = 1 \iff ab = a + b.$$

Nói riêng, cho $b = 3$ thì $a = 1{,}5$. Ta nhận được:

#### Bài toán 67.2
*Cho góc $\widehat{xOy} = 60^\circ$. Trên $Ox$ lấy một điểm $A$ và trên $Oy$ lấy các điểm $B, C, D$ sao cho $OB = OA,\ 2OC = 3OA,\ OD = 2OC$. Chứng minh $\widehat{ABO} = \widehat{ACO} + \widehat{ADO}$.*

#### Bài toán 67.3
*Cho góc vuông $xOy$. Trên $Ox$ lấy một điểm $A$ và trên $Oy$ lấy ba điểm $B, C, D$ sao cho $OA = 1,\ OB = a,\ OC = b,\ OD = c$ ($a < b < c$). Tìm hệ thức liên hệ giữa $a, b, c$ sao cho $\widehat{ABO} = \widehat{ACO} + \widehat{ADO}$.*

**Lời giải.** Đặt $\widehat{ABO} = \alpha,\ \widehat{ACO} = \beta,\ \widehat{ADO} = \gamma$
$$\Rightarrow \tan\alpha = \frac{1}{a},\ \tan\beta = \frac{1}{b},\ \tan\gamma = \frac{1}{c},\ 0 < \alpha, \beta, \gamma < 90^\circ.$$
$$\Rightarrow \tan(\beta + \gamma) = \frac{\tan\beta + \tan\gamma}{1 - \tan\beta \cdot \tan\gamma} = \frac{b + c}{bc - 1}.$$
Do đó: $\beta + \gamma = \alpha \Rightarrow \tan(\beta + \gamma) = \tan\alpha \iff \dfrac{b + c}{bc - 1} = \dfrac{1}{a} \iff a(b + c) = bc - 1$.

Nói riêng, cho $a = 1$ được $b + c = bc - 1$. Ta có:

#### Bài toán 67.3.1
*Cho góc vuông $xOy$. Trên $Ox$ lấy một điểm $A$ và trên $Oy$ lấy ba điểm $B, C, D$ sao cho $OA = OB = 1,\ OC = a,\ OD = b$ ($1 < a < b$). Chứng minh $a + b = ab - 1$ là điều kiện cần và đủ để $\widehat{ABO} = \widehat{ACO} + \widehat{ADO}$.*

— *Lê Quốc Hán (GV Khoa Toán, Đại học Vinh, Nghệ An)*

*Nhận xét.* Hai bạn Nguyễn Văn Lâm, Phạm Xuân Hoàng (8A, THCS Lý Nhật Quang, Đô Lương, Nghệ An) đưa ra $1$ cách giải tương tự lời giải 1; bạn Nguyễn Hùng Cường (xã Nhơn Mỹ, TX. An Nhơn, Bình Định) đưa ra $1$ cách giải tương tự lời giải 4 ở trên. Xin hoan nghênh các bạn.
— *Lê Mai (Hà Nội)*

---

### BÀI TOÁN 69 *(Mời bạn đọc gửi lời giải về Tòa soạn Tạp chí TH&TT trước ngày 28/2/2023)*

*Cho hình chóp $S.ABC$ có đáy là tam giác vuông tại $B$, $AB = a,\ BC = 2a$. Cạnh bên $SA$ vuông góc với mặt phẳng đáy và $SA = a$. Gọi $M$ là trung điểm của $SC$. Tính côsin của góc tạo bởi hai mặt phẳng $(MAB)$ và $(SAB)$.*

— *Nguyễn Hữu Văn (GV THPT Quỳ Châu, Nghệ An)*
