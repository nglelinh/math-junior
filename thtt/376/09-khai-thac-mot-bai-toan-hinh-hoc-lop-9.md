---
layout: thtt_article
title: "Khai thác một bài toán hình học lớp 9"
slug: "09-khai-thac-mot-bai-toan-hinh-hoc-lop-9"
section: "Diễn đàn dạy học toán"
author: "Trần Văn Hinh (GV THCS Nam Giang, Nam Trực, Nam Định)"
issue: 376
month: "10"
year: 2008
magazine_pages: "14–15"
pages: "14–15"
lang: vi
permalink: /thtt/376/09-khai-thac-mot-bai-toan-hinh-hoc-lop-9/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/376/photos/muc-dien-dan.webp' | relative_url }}" alt="Chuyên mục Diễn đàn dạy học toán">
</figure>

Chúng ta xuất phát từ bài toán *(Bài 67, trang 138, SBT Toán 9, tập một, NXBGD-2008)*:

*Cho hai đường tròn $(O)$ và $(O')$ cắt nhau tại $A$ và $B$. Kẻ các đường kính $AOC$ và $AO'D$. Chứng minh rằng ba điểm $C, B, D$ thẳng hàng và $AB \perp CD$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/376/figures/09-hinh-1.svg' | relative_url }}" alt="Hình vẽ hai đường tròn (O) và (O') cắt nhau tại A và B">
  <figcaption>Hình vẽ bài toán xuất phát</figcaption>
</figure>

**Lời giải.** Vì $\triangle ABC$ nội tiếp đường tròn $(O)$ đường kính $AC$ nên $\widehat{ABC} = 90^\circ$, suy ra $AB \perp BC$ tại $B$ $(1)$. Tương tự $\widehat{ABD} = 90^\circ$, suy ra $AB \perp BD$ tại $B$ $(2)$. Từ $(1)$ và $(2)$ suy ra $C, B, D$ thẳng hàng và $AB \perp CD$.

Từ bài toán mở đầu này, bằng cách tìm bài toán đảo, đặc biệt hóa và khai thác các yếu tố mới từ hình vẽ, ta thu được một chuỗi bài toán hay:

**Bài toán 1** *(Bài toán đảo)*. *Cho hai đường tròn $(O)$ và $(O')$ cắt nhau tại $A$ và $B$. Một đường thẳng vuông góc với $AB$ tại $B$ cắt $(O)$ và $(O')$ lần lượt tại $C$ và $D$. Chứng minh rằng $AC$ và $AD$ lần lượt là đường kính của $(O)$ và $(O')$.*

**Bài toán 2.** *Cho hai đường tròn $(O)$ và $(O')$ cắt nhau tại $A$ và $B$. Kẻ các đường kính $AOC$ và $AO'D$ và gọi $G$ là giao điểm của $DO$ và $CO'$. Chứng minh rằng $AG$ đi qua trung điểm của $CD$ và $OO'$.*

**Bài toán 3.** *Cho hai đường tròn $(O)$ và $(O')$ cắt nhau tại $A$ và $B$. Kẻ các đường kính $AOC$ và $AO'D$. Gọi $I$ là trung điểm của $OO'$; $M$ là giao điểm của $AI$ và $CD$; $G$ là giao điểm của $DO$ và $CO'$.*
1) Chứng minh rằng: a) Tứ giác $AOMO'$ là hình bình hành; b) Ba điểm $A, I, G$ thẳng hàng.
2) Trên các nửa đường tròn $(O)$ đường kính $AC$ và $(O')$ đường kính $AD$ không chứa $B$ lần lượt lấy $P$ và $Q$ sao cho $\widehat{AOP} = \widehat{AO'Q}$ với $P$ không thuộc tia $MO$ còn $Q$ không thuộc tia $MO'$. Chứng minh rằng: a) Tam giác $MPQ$ cân; b) Nếu bán kính của $(O)$ lớn hơn bán kính của $(O')$ thì $AP > AQ$.

**Bài toán 4** *(Đặc biệt hóa hai đường tròn bằng nhau)*. *Cho hai đường tròn $(O; R)$ và $(O'; R)$ cắt nhau tại $A$ và $B$. Kẻ các đường kính $AOC$ và $AO'D$.*
1) Tứ giác $AOBO'$ là hình gì? Hãy chứng minh.
2) Phải thêm vào giả thiết điều kiện gì để tứ giác $AOBO'$ là hình vuông?
3) Gọi $d$ là đường thẳng đi qua $B$ và cắt $(O; R)$ và $(O'; R)$ lần lượt ở $E$ và $F$, khi đó trung điểm của $EF$ chuyển động trên đường nào? Giải thích tại sao?

**Bài toán 5.** *Cho hai đường tròn $(O)$ và $(O')$ cắt nhau tại $A$ và $B$. Một đường thẳng vuông góc với $AB$ tại $B$ cắt $(O)$ và $(O')$ lần lượt tại $C$ và $D$. Đường thẳng $CA$ cắt $(O')$ tại $E$, đường thẳng $DA$ cắt $(O)$ tại $F$. Chứng minh rằng:*
1) Bốn điểm $C, F, E, D$ cùng nằm trên một đường tròn.
2) Ba đường thẳng $CF, DE$ và $AB$ đồng quy.
3) Điểm $A$ cách đều ba cạnh của tam giác $BEF$.

**Bài toán 6.** *Cho hai đường tròn $(O)$ và $(O')$ cắt nhau tại $A$ và $B$. Một đường thẳng $d$ bất kì quay quanh $A$ cắt hai đường tròn $(O)$ và $(O')$ lần lượt tại $C$ và $D$. Gọi $P$ là hình chiếu của $O$ trên $CD$ và $Q$ là hình chiếu của $O'$ trên $CD$.*
1) Xác định vị trí của $d$ để độ dài của $CD$ lớn nhất.
2) Khi đường thẳng $d$ quay quanh $A$ thì trung điểm của $PQ$ chuyển động trên đường nào?
3) Gọi $E$ là giao của các đường thẳng $OC$ và $O'D$. Chứng minh rằng đường tròn ngoại tiếp tam giác $BOE$ luôn đi qua một điểm cố định.

**Bài toán 7.** *Cho hai đường tròn $(O; R)$ và $(O'; R)$ cắt nhau tại $A$ và $B$ sao cho $AB = R$. Kẻ các đường kính $AOC$ và $AO'D$. Trên cung nhỏ $BC$ lấy một điểm $M$ (khác $B$ và $C$), gọi giao điểm thứ hai của tia $MB$ với $(O'; R)$ là $P$, các tia $CM$ và $PD$ cắt nhau tại $Q$, các tia $MP$ và $AQ$ cắt nhau tại $K$.*
1) Chứng minh bốn điểm $A, M, Q, P$ cùng nằm trên một đường tròn.
2) Chứng minh tam giác $MPQ$ đều.
3) Tính tỉ số giữa $AK$ và $AQ$.
