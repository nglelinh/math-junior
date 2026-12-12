---
layout: thtt_article
title: "Khai thác một tính chất của hình vuông"
slug: "01-khai-thac-mot-tinh-chat-cua-hinh-vuong"
section: "Dành cho Trung học cơ sở"
author: "Nguyễn Thị Thủy (GV trường THCS Nguyễn Thiện Thuật, Khoái Châu, Hưng Yên)"
issue: 384
month: "06"
year: 2009
magazine_pages: "1, 26"
pages: "1, 26"
lang: vi
permalink: /thtt/384/01-khai-thac-mot-tinh-chat-cua-hinh-vuong/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/384/photos/header-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học cơ sở">
</figure>

Trong hình học THCS có rất nhiều bài toán có mối liên hệ với nhau. Từ một bài toán ban đầu nếu ta chịu khó đào sâu, tìm tòi, phân tích, khai thác sẽ được nhiều bài toán khác khá thú vị. Ta xuất phát từ bài toán sau đây.

### Bài toán 1

*Cho hình vuông $ABCD$ cạnh $a$. $M, N$ theo thứ tự nằm trên cạnh $BC, DC$. Chứng minh rằng điều kiện cần và đủ để chu vi tam giác $CMN$ bằng $2a$ là $\widehat{MAN} = 45^\circ$.*

**Lời giải** (Hình 1). Kí hiệu chu vi tam giác $ABC$ là $\mathscr{C}_{ABC}$. Trên tia đối của tia $DC$ lấy điểm $E$ sao cho $DE = BM$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/384/figures/01-hinh-1.svg' | relative_url }}" alt="Hình 1 — Hình vuông ABCD với điểm E trên tia đối tia DC">
  <figcaption>Hình 1</figcaption>
</figure>

- *Điều kiện cần.* Giả sử $\mathscr{C}_{CMN} = 2a$, lúc đó $MN = BM + ND = NE$. Lại có $\triangle ABM = \triangle ADE$ nên $AM = AE$ và $\widehat{MAB} = \widehat{EAD}$ suy ra $AE \perp AM$. Mặt khác, $\triangle ANM = \triangle ANE$ (c.c.c), suy ra $\widehat{MAN} = \widehat{NAE} = 45^\circ$.
- *Điều kiện đủ.* Giả sử $\widehat{MAN} = 45^\circ$, ta có $\triangle ABM = \triangle ADE$. Suy ra $AM = AE$, $AM \perp AE$. Do đó $\triangle ANM = \triangle ANE$ (c.g.c). Do đó $MN = NE = ND + BM$. Vậy chu vi tam giác $CMN$ bằng $2a$. $\square$

Qua bài toán trên ta thấy rằng khi $\mathscr{C}_{CMN} = 2a$, với điểm $E$ xác định như trên thì $\triangle ANM = \triangle AEN$, dẫn đến hai đường cao hạ từ $A$ của hai tam giác đó bằng nhau. Ta có bài toán sau đây.

### Bài toán 2

*Cho hình vuông $ABCD$ có cạnh bằng $a$. Trên cạnh $BC$ và $CD$ lần lượt lấy điểm $M$ và $N$ sao cho chu vi tam giác $CMN$ bằng $2a$. Hạ $AH \perp MN$ ($H \in MN$). Tìm tập hợp điểm $H$ khi $M, N$ thay đổi.*

**Lời giải** (Hình 2). Vì $\mathscr{C}_{CMN} = 2a$ nên theo Bài toán 1 ta có $\triangle ANM = \triangle ANE$ (c.c.c). Suy ra $AH = AD = a$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/384/figures/01-hinh-2.svg' | relative_url }}" alt="Hình 2 — Chân đường cao H từ A xuống MN">
  <figcaption>Hình 2</figcaption>
</figure>

Mặt khác, khi $M \equiv B$ thì $H \equiv B$, khi $M \equiv C$ thì $H \equiv D$, do đó $H$ nằm trên cung tròn $BD$ của đường tròn tâm $A$, bán kính $a$. Phần đảo xin dành cho bạn đọc. $\square$

*Nhận xét.* Do $AH = a$ không đổi nên đường thẳng $MN$ luôn tiếp xúc với đường tròn $(A, a)$ cố định. Ta có bài toán sau.

### Bài toán 3

*Trong hệ trục tọa độ vuông góc $Oxy$ lấy điểm $M$ trên tia $Ox$, $N$ trên tia $Oy$ sao cho $\mathscr{C}_{OMN} = 2a$ không đổi. Chứng minh rằng $MN$ luôn tiếp xúc với một đường tròn cố định.*

**Lời giải** (Hình 3). Trên tia $Ox$ lấy điểm $A$, trên tia $Oy$ lấy điểm $B$ sao cho $OA = OB = a$. Dựng hình vuông $OACB$, khi đó $C$ cố định. Theo Nhận xét trên, $MN$ luôn tiếp xúc với đường tròn $(C, a)$ tâm $C$ bán kính $a$ cố định. $\square$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/384/figures/01-hinh-3.svg' | relative_url }}" alt="Hình 3 — Hình vuông OACB trên hệ trục tọa độ Oxy">
  <figcaption>Hình 3</figcaption>
</figure>

Tiếp tục khai thác ta có bài toán sau.

### Bài toán 4

*Cho hình vuông $ABCD$ có cạnh bằng $a$. Trên các cạnh $BC, CD$ lần lượt lấy điểm $M, N$ sao cho $\mathscr{C}_{CMN}$ bằng $2a$. Đường chéo $BD$ cắt $AM$ và $AN$ lần lượt tại $P$ và $Q$. Chứng minh rằng các đoạn thẳng $BP, PQ, QD$ lập thành ba cạnh của một tam giác vuông.*

**Lời giải** (Hình 4). Dễ thấy $AM$ là đường trung trực của cạnh $BH$, suy ra $HP = PB$ và $\widehat{AHP} = \widehat{ABP} = 45^\circ$ $(1)$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/384/figures/01-hinh-4.svg' | relative_url }}" alt="Hình 4 — Đường chéo BD cắt AM, AN tại P, Q">
  <figcaption>Hình 4</figcaption>
</figure>

Tương tự, $AN$ là đường trung trực của cạnh $DH$, suy ra $QH = QD$ và $\widehat{AHQ} = \widehat{ADQ} = 45^\circ$ $(2)$.

Từ $(1)$ và $(2)$ suy ra $\widehat{PHQ} = 90^\circ$. Do đó ba cạnh $BP, PQ, QD$ lập thành ba cạnh của một tam giác vuông. $\square$

### Bài toán 5

*Cho hình vuông đơn vị $ABCD$. Trên cạnh $BC$ lấy điểm $M$, trên cạnh $CD$ lấy điểm $N$ sao cho $\widehat{MAN} = 45^\circ$. Xác định vị trí của $M, N$ để diện tích tam giác $CMN$ là lớn nhất.*

**Lời giải** (Hình 4). Theo Bài toán 1 thì $\mathscr{C}_{CMN} = 2$. Sử dụng BĐT Cauchy cho hai số dương ta có

$$MN = \sqrt{CM^2 + CN^2} \ge \sqrt{2CM \cdot CN} = 2\sqrt{S_{CMN}};$$

$$CM + CN \ge 2\sqrt{CM \cdot CN} = 2\sqrt{2}\sqrt{S_{CMN}}.$$

Suy ra $2 = MN + CM + CN \ge (2 + 2\sqrt{2})\sqrt{S_{CMN}}$. Dẫn đến $S_{CMN} \le \dfrac{1}{3 + 2\sqrt{2}}$. Đẳng thức xảy ra khi và chỉ khi $CM = CN = 2 - \sqrt{2}$. $\square$

Tiếp tục khai thác bài toán 1, ta có bài toán sau.

### Bài toán 6

*Với giả thiết như ở bài toán 5. Xác định vị trí của $M, N$ sao cho $MN$ nhỏ nhất.*

Lời giải bài toán 6 xin dành cho bạn đọc. Trên đây là một vài ý kiến về cách khai thác một tính chất của hình vuông. Rất mong nhận được sự góp ý của bạn đọc.
