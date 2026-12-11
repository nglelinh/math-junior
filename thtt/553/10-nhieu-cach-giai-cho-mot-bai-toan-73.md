---
layout: thtt_article
title: "Nhiều cách giải cho một bài toán — Bài toán 73 & Bài toán 75"
slug: "10-nhieu-cach-giai-cho-mot-bai-toan-73"
section: "Nhiều cách giải cho một bài toán"
author: "Đào Quốc Chung, Lê Mai & Võ Mộng Trinh"
issue: 553
month: 7
year: 2023
magazine_pages: "43–45"
lang: vi
permalink: /thtt/553/10-nhieu-cach-giai-cho-mot-bai-toan-73/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/553/photos/sec-nhieu-cach-giai.webp' | relative_url }}" alt="Chuyên mục Nhiều cách giải cho một bài toán">
</figure>

## Giải Bài toán 73

**BÀI TOÁN 73.** *Cho hình vuông $ABCD$. Gọi $E$ là điểm nằm giữa hai điểm $D$ và $C$. Tia phân giác của $\widehat{ABE}$ cắt $AD$ tại $K$. Chứng minh*
$$BE = AK + CE.$$

**Phân tích, tìm lời giải.** Từ kết luận của bài toán: $BE = AK + CE$, rất tự nhiên ta lấy điểm $I$ trên đoạn $BE$ sao cho $EI = CE$, rồi chứng minh $BI = AK$ thì vấn đề được giải quyết. Do đó ta có cách giải thứ nhất như sau:

### Cách 1

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/553/figures/fig-10-h1.svg' | relative_url }}" alt="Hình 1 — Minh họa Cách 1, Cách 2, Cách 3 Bài toán 73">
  <figcaption>Hình 1</figcaption>
</figure>

Vì $BC < BE$ nên $DC < BE$. Mà $CE < DC$ nên $EC < BE$. Trên đoạn $EB$ lấy điểm $I$ sao cho $EI = EC$, tia $CI$ cắt $AB$ tại $F$ và cắt $BK$ tại $H$.

Khi đó $\triangle IEC$ cân tại $E \Rightarrow \widehat{I_2} = \widehat{C_1}$. Ta lại có:
$$\widehat{F_1} = \widehat{C_1} \; (AB \parallel CD), \quad \widehat{I_1} = \widehat{I_2} \Rightarrow \widehat{I_1} = \widehat{F_1} \Rightarrow \triangle FBI \text{ cân tại } B.$$

Mà $BH$ là đường phân giác nên cũng là đường cao, suy ra $BK \perp CF \Rightarrow \triangle ABK = \triangle BCF$ (g.c.g) $\Rightarrow AK = BF$.

Vì $EI = EC < EB$ nên $I$ nằm giữa $E$ và $B \Rightarrow BE = EI + BI$. Mà $AK = BI \; (= BF)$, $EI = EC$ nên $BE = AK + CE$.

*Với cách nghĩ tương tự ta có thể tạo ra trên đoạn $BE$ một đoạn thẳng bằng $AK$, rồi chứng minh phần còn lại của đoạn $BE$ bằng $EC$. Do vậy ta nghĩ đến sự liên hệ giữa quan hệ bằng nhau và vuông góc trong hình vuông kết hợp với tính chất tam giác cân, ta có cách giải thứ 2 như sau:*

### Cách 2

Trên cạnh $AB$ lấy điểm $F$ sao cho $BF = AK$. Gọi $H, I$ lần lượt là giao điểm của $CF$ với các đường thẳng $BK$ và $BE$.

Khi đó, $\triangle ABK = \triangle BCF$ (c.g.c) $\Rightarrow \widehat{B_1} = \widehat{C_2}$.

Mà $\widehat{C_2} + \widehat{F_1} = 90^\circ \Rightarrow \widehat{B_1} + \widehat{F_1} = 90^\circ \Rightarrow BK \perp CF$.

$\triangle BFI$ có đường cao $BH$ cũng là đường phân giác nên tam giác $BFI$ cân tại $B \Rightarrow BF = BI$ và $\widehat{F_1} = \widehat{I_1}$.

Ta lại có: $\widehat{F_1} = \widehat{C_1} \; (AB \parallel CD)$, $\widehat{I_1} = \widehat{I_2}$, do đó $\widehat{C_1} = \widehat{I_2} \Rightarrow \triangle IEC$ cân tại $E \Rightarrow EI = EC$.

Ta có: $AK = BI \; (= BF)$, $EC = EI \Rightarrow AK + EC = BI + EI = BE$. Vậy $BE = AK + CE$.

*Qua cách giải này ta có ý nghĩ tạo quan hệ vuông góc trước để tạo các đoạn thẳng bằng $AK$ và $CE$, cụ thể như sau:*

### Cách 3

Từ $C$ vẽ đường thẳng vuông góc với $BK$ cắt các đường thẳng $AB, BK, BE$ lần lượt tại $F, H$ và $I$.

Khi đó, $\triangle BFI$ có đường cao $BH$ cũng là đường phân giác nên tam giác $BFI$ cân tại $B \Rightarrow BF = BI$ và $\widehat{F_1} = \widehat{I_1}$.

Ta lại có: $\widehat{F_1} = \widehat{C_1} \; (AB \parallel CD)$, $\widehat{I_1} = \widehat{I_2}$, do đó $\widehat{C_1} = \widehat{I_2} \Rightarrow \triangle IEC$ cân tại $E \Rightarrow EI = EC$.

Mặt khác, vì $BH \perp CF \Rightarrow \widehat{F_1} + \widehat{B_1} = 90^\circ$. Mà tam giác $BFC$ vuông tại $B$ nên $\widehat{F_1} + \widehat{C_2} = 90^\circ \Rightarrow \widehat{B_1} = \widehat{C_2} \Rightarrow \triangle ABK = \triangle BCF$ (g.c.g) $\Rightarrow AK = BF$. Vì $AK = BI \; (= BF)$, $EC = EI \Rightarrow AK + EC = BI + EI = BE$ hay $BE = AK + CE$.

### Cách 4

*Tạo ra đoạn thẳng bằng tổng $AK + CE$ rồi chứng minh $BE$ bằng đoạn thẳng vừa tạo, cụ thể:*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/553/figures/fig-10-h2.svg' | relative_url }}" alt="Hình 2 — Minh họa Cách 4, Cách 5, Cách 6 Bài toán 73">
  <figcaption>Hình 2</figcaption>
</figure>

Trên tia đối của tia $CD$ lấy điểm $G$ sao cho $CG = AK$, khi đó $\triangle ABK = \triangle CBG$ (c.g.c). Do đó ta suy ra: $\widehat{B_3} = \widehat{B_1} = \widehat{B_2} \Rightarrow \widehat{B_1} + \widehat{EBC} = \widehat{B_3} + \widehat{EBC} \Rightarrow \widehat{KBC} = \widehat{EBG}$.

Ta lại có: $\widehat{B_1} + \widehat{KBC} = 90^\circ \Rightarrow \widehat{B_3} + \widehat{EBG} = 90^\circ$.

Mà $\widehat{B_3} + \widehat{G_1} = 90^\circ \Rightarrow \widehat{G_1} = \widehat{EBG} \Rightarrow \triangle EBG$ cân tại $E$ nên $EB = EG \Rightarrow EB = EC + AK$.

### Cách 5

Qua $B$ vẽ đường thẳng vuông góc với $BK$ cắt $DC$ tại $G$.

Ta có: $\widehat{B_1} = \widehat{B_3}$ (vì cùng phụ với $\widehat{KBC}$), do đó $\triangle ABK = \triangle CBG$ (g.c.g) $\Rightarrow AK = CG \Rightarrow EG = EC + AK$.

Ta lại có: $\widehat{B_2} + \widehat{EBG} = 90^\circ$, $\widehat{B_3} + \widehat{G_1} = 90^\circ \Rightarrow \widehat{EBG} = \widehat{G_1} \Rightarrow \triangle EBG$ cân tại $E \Rightarrow EB = EG$. Mà $EG = EC + AK$ nên $EB = EC + AK$.

### Cách 6

Trên tia $EC$ lấy điểm $G$ sao cho $EG = EB$. Vì $EC < EB$ nên $EC < EG$ nên ba điểm $E, C, G$ thẳng hàng theo thứ tự.

Ta có tam giác $EBG$ cân tại $E \Rightarrow \widehat{G_1} = \widehat{EBG}$.

Vì $\widehat{G_1} + \widehat{B_3} = 90^\circ \Rightarrow \widehat{EBG} + \widehat{B_3} = 90^\circ \iff \widehat{EBC} + 2\widehat{B_3} = 90^\circ$.

Mà $\widehat{EBC} + \widehat{B_1} + \widehat{B_2} = 90^\circ \iff \widehat{EBC} + 2\widehat{B_1} = 90^\circ$, do đó $\widehat{B_3} = \widehat{B_1} = \widehat{B_2} \Rightarrow \triangle ABK = \triangle CBG$ (g.c.g) $\Rightarrow AK = CG \Rightarrow EG = EC + AK \Rightarrow BE = CE + AK$.

### Cách 7

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/553/figures/fig-10-h3.svg' | relative_url }}" alt="Hình 3 — Minh họa Cách 7, Cách 8 Bài toán 73">
  <figcaption>Hình 3</figcaption>
</figure>

Trên tia đối của tia $AK$ lấy điểm $M$ sao cho $AM = EC$. Khi đó:
$$\triangle ABM = \triangle CBE \text{ (c.g.c)} \Rightarrow \widehat{EBC} = \widehat{ABM}.$$
Mà $\widehat{B_1} = \widehat{B_2} \Rightarrow \widehat{EBC} + \widehat{B_2} = \widehat{ABM} + \widehat{B_1} \iff \widehat{MBK} = \widehat{CBK}$.

Mặt khác, ta lại có $\widehat{CBK} = \widehat{K_1}$ (so le trong) nên $\widehat{MBK} = \widehat{K_1}$. Do đó $\triangle MBK$ cân tại $M \Rightarrow MB = MK$.

Ta lại có: $\triangle ABM = \triangle CBE$ (c.g.c) $\Rightarrow MB = BE$. Suy ra $BE = MK \Rightarrow BE = AM + AK$ nên $BE = AK + CE$.

### Cách 8

Qua $B$ vẽ đường thẳng vuông góc với $BE$ cắt tia $KA$ tại $M$.

Ta có: $\widehat{EBC} = \widehat{ABM}$ (vì cùng phụ với $\widehat{ABE}$) $\Rightarrow \triangle ABM = \triangle CBE$ (c.g.c) $\Rightarrow AM = EC$.

Suy ra: $AK + CE = AK + AM = MK$.

Ta lại có $\widehat{EBC} = \widehat{ABM}$, $\widehat{B_1} = \widehat{B_2} \Rightarrow \widehat{EBC} + \widehat{B_2} = \widehat{ABM} + \widehat{B_1} \iff \widehat{MBK} = \widehat{CBK}$.

Mặt khác, ta lại có $\widehat{CBK} = \widehat{K_1}$ (so le trong) nên $\widehat{MBK} = \widehat{K_1}$. Do đó $\triangle MBK$ cân tại $M$ suy ra $MB = MK$.

Ta lại có $\triangle ABM = \triangle CBE$ (c.g.c) $\Rightarrow MB = BE$ nên $BE = MK$ hay $BE = AK + CE$.

### Cách 9

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/553/figures/fig-10-h4.svg' | relative_url }}" alt="Hình 4 — Minh họa Cách 9 Bài toán 73">
  <figcaption>Hình 4</figcaption>
</figure>

Từ $C$ và $E$ vẽ các đường thẳng vuông góc với $BK$ cắt đường thẳng $AB$ theo thứ tự tại $F$ và $N$.

Khi đó tam giác $BNE$ có $BK$ vuông góc với $NE$ và $\widehat{B_1} = \widehat{B_2}$ nên tam giác $BNE$ cân tại $B$, suy ra $BE = BN$.

Mà tứ giác $ECFN$ có $NF \parallel EC$, $NE \parallel CF$ nên $ECFN$ là hình bình hành $\Rightarrow CE = NF$.

Mặt khác, $\triangle ABK = \triangle BCF$ (g.c.g) $\Rightarrow AK = BF$.

Do đó: $BF + NF = AK + CE \Rightarrow BN = AK + CE$, mà $BN = BE \Rightarrow BE = AK + CE$.

*Đào Quốc Chung (GV THCS Vạn Phong, Diễn Châu, Nghệ An)*

*Nhận xét.* Ghi nhận các bạn học sinh và giáo viên tại Nghệ An, Long An và TP. Hồ Chí Minh đã đóng góp thêm các cách giải tương tự Cách 4, Cách 5 và cách dùng lượng giác (đặt $\widehat{ABK} = \alpha$, biểu diễn $BE, AK, EC$ theo cạnh hình vuông $a$ và các hàm số lượng giác của $\alpha$). — **Lê Mai (Hà Nội)**

---

## Đề Bài toán 75

*Mời các bạn gửi lời giải Bài toán 75 về Tòa soạn Tạp chí TH&TT trước ngày 31/8/2023.*

**BÀI TOÁN 75.** *Cho tam giác $ABC$ vuông tại $A$, đường cao $AH$, điểm $D$ đối xứng với $A$ qua $B$. Đường thẳng đi qua $A$ và vuông góc với $DH$ cắt $BC$ tại $I$. Chứng minh $IH = IC$.*

*Võ Mộng Trinh (GV THCS Cát Minh, Phù Cát, Bình Định)*
