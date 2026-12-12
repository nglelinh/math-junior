---
layout: thtt_article
title: "Nhiều cách giải cho một bài toán (Bài toán 25 & Bài toán 27)"
slug: nhieu-cach-giai-cho-mot-bai-toan
section: Nhiều cách giải cho một bài toán
author: Phan Đình Ánh, Lê Mai & Đậu Công Nho
issue: 504
month: "06"
year: 2019
magazine_pages: "44–45"
pages: [46, 47]
lang: vi
permalink: /thtt/504/nhieu-cach-giai-cho-mot-bai-toan/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/504/photos/header-nhieu-cach-giai.webp' | relative_url }}" alt="Tiêu đề mục Nhiều cách giải cho một bài toán">
</figure>

## Bài toán 25

**Đề bài.** Cho hình vuông $ABCD$ và điểm $M$ trên cạnh $CD$ sao cho $CM = 2DM$. Gọi $E$ là giao điểm của đường thẳng $AM$ và đường thẳng $BD$. $N$ là trung điểm của $BC$. Chứng minh rằng đường thẳng $AM$ vuông góc với đường thẳng $EN$.

### Lời giải

**Cách 1.** Gọi $K$ là giao điểm của $CE$ với $AD$, $H$ là chân đường vuông góc kẻ từ $E$ trên cạnh $AD$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/504/figures/hinh-43-ncg-c1.svg' | relative_url }}" alt="Hình minh họa Cách 1 Bài toán 25">
  <figcaption>Hình vẽ minh họa Cách 1</figcaption>
</figure>

Ta có $\triangle AED = \triangle CED$ (c.g.c) $\Rightarrow \widehat{MAD} = \widehat{KCD} \Rightarrow \triangle ADM = \triangle CDK$ (g.c.g) $\Rightarrow \widehat{AMD} = \widehat{CKD}$. Mà $\widehat{DKC} = \widehat{KCB}$ (so le trong), nên $\widehat{AMD} = \widehat{KCB}$ $(1)$.

Gọi $I$ là giao điểm của $HE$ với $BC$, thì $\dfrac{CI}{IB} = \dfrac{DE}{EB} = \dfrac{DM}{AB} = \dfrac{1}{3}$. Suy ra $I$ là trung điểm của $CN$. Khi đó $\triangle ENC$ cân tại $E$ nên $\widehat{ENC} = \widehat{KCB}$ $(2)$.

Từ $(1)$ và $(2)$ suy ra $\widehat{AMD} = \widehat{ENC}$. Do đó, tứ giác $EMCN$ nội tiếp. Mà $\widehat{NCM} = 90^\circ$ nên $\widehat{MEN} = 90^\circ$, hay $AM \perp NE$.

**Cách 2.** Đặt cạnh hình vuông bằng $a$. Khi đó $CN = \dfrac{a}{2};\; CM = \dfrac{2a}{3};\; MN = \sqrt{CN^2 + CM^2} = \dfrac{5a}{6}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/504/figures/hinh-44-ncg-c2.svg' | relative_url }}" alt="Hình minh họa Cách 2 Bài toán 25">
  <figcaption>Hình vẽ minh họa Cách 2</figcaption>
</figure>

Trên tia đối của tia $BC$ lấy điểm $K$ sao cho $KB = DM$. Ta có $\triangle ADM = \triangle ABK$, suy ra $\widehat{KAB} = \widehat{DAM}$, do đó $\widehat{KAM} = 90^\circ$. Lại có
$$NK = BN + KB = BN + DM = \frac{a}{2} + \frac{a}{3} = \frac{5a}{6} \Rightarrow NK = NM,$$
suy ra $\triangle AKN = \triangle AMN$ (c.c.c) $\Rightarrow \widehat{MAN} = \widehat{KAN} = 45^\circ$. Vậy tứ giác $AENB$ nội tiếp (do $\widehat{EAN} = \widehat{EBN} = 45^\circ$). Mà $\widehat{ABN} = 90^\circ$ nên $\widehat{AEN} = 90^\circ$, hay $AM \perp EN$.

**Cách 3.** Gọi $F$ là giao điểm của $AN$ với $BD$ thì $F$ là trọng tâm $\triangle ABC$. Đặt cạnh hình vuông $ABCD$ là $a$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/504/figures/hinh-45-ncg-c3.svg' | relative_url }}" alt="Hình minh họa Cách 3 Bài toán 25">
  <figcaption>Hình vẽ minh họa Cách 3</figcaption>
</figure>

Ta có $AF = \dfrac{2}{3}AN = \dfrac{a\sqrt{5}}{3};\; BF = \dfrac{1}{3}BD = \dfrac{a\sqrt{2}}{3}$, suy ra $\dfrac{AF}{BF} = \dfrac{\sqrt{10}}{2}$ $(1)$.

Lại có $NF = \dfrac{1}{3}AN = \dfrac{a\sqrt{5}}{6};\; EF = BD - BF - ED = a\sqrt{2} - \dfrac{1}{3}a\sqrt{2} - \dfrac{1}{4}a\sqrt{2} = \dfrac{5a\sqrt{2}}{12}$ nên $\dfrac{EF}{NF} = \dfrac{\sqrt{10}}{2}$ $(2)$.

Từ $(1)$ và $(2)$ ta có $\dfrac{AF}{BF} = \dfrac{EF}{NF} \Rightarrow \triangle AFE \backsim \triangle BFN$ (c.g.c) $\Rightarrow \widehat{EAN} = \widehat{EBN} = 45^\circ \Rightarrow$ tứ giác $AENB$ nội tiếp. Mà $\widehat{ABN} = 90^\circ$ nên $\widehat{AEN} = 90^\circ$, hay $AM \perp EN$.

**Cách 4.** Đặt cạnh hình vuông là $a$. Lấy các điểm $K, P$ trên cạnh $BC$ sao cho $BK = KN = NP = PC$. Kẻ $KI \parallel NH \parallel PE$ ($I, H$ thuộc $AM$).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/504/figures/hinh-46-ncg-c4.svg' | relative_url }}" alt="Hình minh họa Cách 4 Bài toán 25">
  <figcaption>Hình vẽ minh họa Cách 4</figcaption>
</figure>

Ta có $NH = \dfrac{AD + CM}{2} = \dfrac{5a}{6};\; IK = \dfrac{AB + NH}{2} = \dfrac{11a}{12};\; EP = \dfrac{CM + NH}{2} = \dfrac{9a}{12};\; NP = \dfrac{a}{4}$. Do đó
$$\tan \widehat{ENP} = \frac{EP}{NP} = 3; \qquad \tan \widehat{AMD} = \frac{AD}{DM} = 3.$$
Suy ra $\widehat{ENP} = \widehat{AMD}$, do đó tứ giác $EMCN$ nội tiếp. Mà $\widehat{NCM} = 90^\circ$ nên $\widehat{MEN} = 90^\circ$, hay $AM \perp EN$.

**Cách 5.** Kẻ $NK \perp BD$. Ta có $KN = \dfrac{1}{4}AC = \dfrac{a\sqrt{2}}{4}$; $KE = BD - BK - ED = a\sqrt{2} - \dfrac{a\sqrt{2}}{4} - \dfrac{a\sqrt{2}}{4} = \dfrac{a\sqrt{2}}{2} \Rightarrow \dfrac{KN}{KE} = \dfrac{1}{2}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/504/figures/hinh-47-ncg-c5.svg' | relative_url }}" alt="Hình minh họa Cách 5 Bài toán 25">
  <figcaption>Hình vẽ minh họa Cách 5</figcaption>
</figure>

Mà $\dfrac{BN}{BA} = \dfrac{1}{2}$ nên $\triangle EKN \backsim \triangle ABN$ (c.g.c) $\Rightarrow \widehat{BAN} = \widehat{BEN}$. Suy ra tứ giác $AENB$ nội tiếp. Mà $\widehat{ABN} = 90^\circ$ nên $\widehat{AEN} = 90^\circ$. Vậy $AM \perp EN$.

**Cách 6.** Đặt cạnh của hình vuông $ABCD$ là $a$. Gọi $O$ là tâm hình vuông.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/504/figures/hinh-48-ncg-c6.svg' | relative_url }}" alt="Hình minh họa Cách 6 Bài toán 25">
  <figcaption>Hình vẽ minh họa Cách 6</figcaption>
</figure>

Ta có $DE = \dfrac{BD}{4} = \dfrac{a\sqrt{2}}{4} \Rightarrow OE = \dfrac{a\sqrt{2}}{4};\; AO = \dfrac{a\sqrt{2}}{2} \Rightarrow \dfrac{AO}{OE} = 2$. Do $\dfrac{AB}{BN} = 2$ nên $\triangle ABN \backsim \triangle AOE$ (c.g.c) $\Rightarrow \widehat{AEO} = \widehat{ANB} \Rightarrow \widehat{AEB} = \widehat{ANB}$. Suy ra tứ giác $AENB$ nội tiếp. Mà $\widehat{ABN} = 90^\circ$ nên $\widehat{AEN} = 90^\circ$. Vậy $AM \perp EN$.

### Lưu ý mở rộng

Trong *Cách 2* ta thấy $CN + CM + MN = 2a$. Từ đây ta có thể phát biểu bài toán tổng quát như sau: *Cho hình vuông $ABCD$ cạnh bằng $a$. Điểm $M$ trên cạnh $CD$ sao cho $CM = ma$, trên cạnh $BC$ lấy điểm $N$ sao cho $CN = na$. Gọi $E$ là giao điểm của đường thẳng $AM$ và đường thẳng $BD$. Biết rằng $m + n + \sqrt{m^2 + n^2} = 2$; $m, n$ là các số hữu tỉ dương. Chứng minh rằng:*
a) *Đường thẳng $AM$ vuông góc với đường thẳng $EN$.*
b) *Đường thẳng $MN$ luôn tiếp xúc với một đường tròn cố định.*
c) *Tìm giá trị lớn nhất, giá trị nhỏ nhất của diện tích tam giác $AMN$.*

*PHAN ĐÌNH ÁNH (GV THCS Thạch Kim, Lộc Hà, Hà Tĩnh)*

*Nhận xét.* Ngoài $6$ cách giải nêu trên của bạn *Phan Đình Ánh*, Tòa soạn Tạp chí TH&TT còn nhận được một số cách giải tương tự cho Bài toán 25 từ các bạn ở Hải Dương, Điện Biên, Quảng Ngãi, Bình Phước. Xin hoan nghênh tất cả các bạn.

*LÊ MAI (Hà Nội)*

## Bài toán đề nghị

*Mời các bạn gửi lời giải Bài toán 27 dưới đây về Tòa soạn Tạp chí TH&TT trước ngày 31.7.2019.*

**Bài toán 27.** Cho hình chữ nhật $ABCD$ có $M, N$ theo thứ tự là trung điểm của $AD, BC$. Gọi $E$ là một điểm bất kỳ thuộc tia đối của tia $DC$, $K$ là giao điểm của $EM$ và $AC$. Chứng minh rằng $NM$ là tia phân giác của góc $\widehat{KNE}$.

*ĐẬU CÔNG NHO (GV THCS Cao Xuân Huy, Diễn Châu, Nghệ An)*
