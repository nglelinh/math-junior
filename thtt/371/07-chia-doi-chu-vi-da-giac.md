---
layout: thtt_article
title: "Giải đáp: Chia đôi chu vi đa giác"
slug: "07-chia-doi-chu-vi-da-giac"
section: "Toán học muôn màu"
author: "Phi Phi"
issue: 371
month: "05"
year: 2008
magazine_pages: "12"
pages: "12"
lang: vi
permalink: /thtt/371/07-chia-doi-chu-vi-da-giac/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/371/photos/banner-muonmau.webp' | relative_url }}" alt="Chuyên mục Toán học muôn màu">
</figure>

*(Đề đăng trên THTT số 365 tháng 11.2007)*

**Nhận xét.** Nếu coi chu vi đa giác lồi là một đường khép kín không tự cắt thì ta chỉ cần kẻ một đường thẳng nào đó cắt các cạnh của đa giác tại $M, N$ mà chia đôi chu vi đa giác (giả sử điểm $M$ gần điểm cố định $P$ hơn điểm $N$), sau đó lấy điểm $Q$ sao cho trên đường khép kín các khoảng cách $MP$ và $NQ$ bằng nhau và cùng chiều thì $PQ$ chia đôi chu vi đa giác.

### 1) Chia đôi chu vi tam giác $ABC$

Giả sử $AC \le BC$. Dưới đây là hai cách chia đơn giản.

**Cách 1.** Trên đường thẳng $AB$ lấy các điểm $E, F$ ($A$ nằm giữa $E, B$ và $B$ nằm giữa $A, F$) sao cho $AE = AC$ và $BF = BC$ (h. 1).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/371/figures/hinh-01-chia-doi-chu-vi.svg' | relative_url }}" alt="Hình 1 — Chia đôi chu vi tam giác ABC (Cách 1)">
  <figcaption>Hình 1</figcaption>
</figure>

Lấy trung điểm $M$ của $EF$ thì do $AC \le BC < CA + AB$ nên $M$ thuộc đoạn $AB$ và $CA + AM = CB + BM$. Giả sử $P$ thuộc đoạn $AM$ (làm tương tự với các trường hợp khác), trên tia $CB$ lấy điểm $Q$ sao cho $CQ = MP$ thì $PQ$ chia đôi chu vi tam giác $ABC$.

**Cách 2.** Lấy trung điểm $M$ của $AB$ (h. 2). Trên tia $BC$ lấy điểm $F$ sao cho $BF = AC$ thì $F$ thuộc đoạn $BC$. Lấy trung điểm $N$ của $CF$ thì $MA + AC + CN = MB + BN$. Giả sử $P$ thuộc đoạn $AM$ (làm tương tự với các trường hợp khác), trên tia $NB$ lấy $NQ = MP$ thì $PQ$ chia đôi chu vi tam giác $ABC$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/371/figures/hinh-02-chia-doi-chu-vi.svg' | relative_url }}" alt="Hình 2 — Chia đôi chu vi tam giác ABC (Cách 2)">
  <figcaption>Hình 2</figcaption>
</figure>

### 2) Chia đôi chu vi tứ giác $ABCD$

Giả sử $AD + DC \le AB + BC$. Lấy các điểm $E, G$ trên tia đối của tia $AB$ ($G$ nằm giữa $E, A$) sao cho $AG = AD$ và $GE = DC$ (h. 3). Trên tia đối của tia $BA$ lấy điểm $F$ sao cho $BF = BC$. Lấy điểm $M$ là trung điểm của $EF$ thì $M$ thuộc đoạn $AB$ và $CD + DA + AM = CB + BM$. Giả sử $P$ thuộc đoạn $AM$ (làm tương tự với các trường hợp khác), trên tia $CB$ lấy điểm $Q$ sao cho $CQ = MP$ thì $PQ$ chia đôi chu vi tứ giác $ABCD$. Với $AB + BC < AD + DC$ ta làm tương tự.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/371/figures/hinh-03-chia-doi-chu-vi.svg' | relative_url }}" alt="Hình 3 — Chia đôi chu vi tứ giác ABCD">
  <figcaption>Hình 3</figcaption>
</figure>

Nhiều bạn không chú ý đến nhận xét trên nên đưa ra nhiều cách giải phức tạp. Bạn *Thiều Đăng Ba*, lớp 10 chuyên toán, THPT chuyên Hà Tĩnh có lời giải tốt, được nhận tặng phẩm.
