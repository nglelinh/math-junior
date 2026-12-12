---
layout: thtt_article
title: "Cắt giấy một nhát thành hình sao — Giải đáp: Bài toán cầu phương hình tròn"
slug: "14-toan-hoc-muon-mau"
section: "Toán học muôn màu"
author: "Phi Phi"
issue: 302
month: "08"
year: 2002
magazine_pages: "Bìa 3"
pages: "Bìa 3"
lang: vi
permalink: /thtt/302/14-toan-hoc-muon-mau/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/302/photos/banner-toan-hoc-muon-mau.webp' | relative_url }}" alt="Toán học muôn màu">
</figure>

## Cắt giấy một nhát thành hình sao

Muốn cắt giấy thành hình sao với mục đích trang trí (độ chính xác không quá cao) ta thường sử dụng tính chất đối xứng qua trục của một hình để gấp giấy theo trục nhiều lần, cuối cùng chỉ cần cắt 1 nhát theo 1 đường thẳng là được hình sao.

Để cho gọn ta kí hiệu $A \xrightarrow{d} A'$ là thao tác gấp giấy theo đường thẳng $d$ để điểm $A$ trùng với điểm $A'$.

### Cắt mảnh giấy thành hình vuông (h.1)

1. $Av \xrightarrow{xy} At$;
2. $Ay \xrightarrow{At} Ax$. Lấy $B$ trên $At$;
3. $AB \xrightarrow{Az} AC$ có $C$;
4. Mở nếp gấp $Az$. Cắt theo $BC$. Mở hết các nếp gấp được hình vuông.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/302/figures/hinh-thmm-1-cat-hinh-vuong.svg' | relative_url }}" alt="Hình 1: Cắt mảnh giấy thành hình vuông">
  <figcaption>Hình 1</figcaption>
</figure>

### Cắt giấy hình vuông thành hình sao 4 cánh, 8 cánh (h.2)

Có mảnh giấy hình vuông $ABCD$:
1. $BC \xrightarrow{EF} AD$;
2. $FD \xrightarrow{GH} EA$;
3. $GH \xrightarrow{GA} GE$;
4. $E \xrightarrow{MN} G$;
5. Mở nếp gấp $MN$, cắt theo $AM$. Mở các nếp gấp được hình sao 4 cánh đều.

Nếu sau (4) mở nếp gấp $MN$ rồi thực hiện:
5. $GK \xrightarrow{GN} GE$ có $N$;
6. Cắt theo $EN$. Mở các nếp gấp được hình sao 8 cánh đều mà các cạnh cách nhau 2 cánh thì thẳng hàng.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/302/figures/hinh-thmm-2-hinh-sao-4-8-canh.svg' | relative_url }}" alt="Hình 2: Cắt hình vuông thành hình sao 4 cánh, 8 cánh">
  <figcaption>Hình 2</figcaption>
</figure>

**Dành cho bạn đọc:** Từ mảnh giấy hình vuông hãy trình bày cách gấp giấy rồi cắt 1 nhát để được:
1. Hình sao 6 cánh đều;
2. Hình sao 5 cánh (gần) đều mà các cạnh cách nhau 1 cánh thì thẳng hàng.

## Giải đáp: Bài toán cầu phương hình tròn

Giả sử hình tròn $(T)$ bán kính $r$ và hình vuông $(V)$ cạnh $x$ có diện tích bằng nhau $S_T = S_V$. Trong *Toán học muôn màu* THTT số 293 (11/2001) đã chỉ ra nhiều cách dựng đoạn $\pi r$.

1. *Dựng $x = \sqrt{\pi}\,r \approx 1{,}77245r$:* $BH = r,\; CH = \pi r,\; AH \perp BC$. Có $AH^2 = BH \cdot CH \implies x = AH = \sqrt{\pi}\,r$ (h.3).
2. *Dựng $r = x/\sqrt{\pi} \approx 0{,}56419x$:* $BC = \sqrt{\pi}\,x,\; BA = x,\; AH \perp BC$. Có $BH \cdot BC = BA^2 \implies r = BH = x/\sqrt{\pi}$ (h.3).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/302/figures/hinh-thmm-3-cau-phuong.svg' | relative_url }}" alt="Hình 3: Dựng trung bình nhân bằng nửa đường tròn">
  <figcaption>Hình 3</figcaption>
</figure>

Các cách dựng gần đúng sau khá đơn giản:
- **Hình 4:** $AB = AD = BD = r$, $OE = OD = \dfrac{\sqrt{3}r}{2}$, $DF = 3r$, $x = EF = \left(3 - \dfrac{\sqrt{6}}{2}\right)r \approx 1{,}77525r$, sai số $\Delta x = 0{,}0029r$.
- **Hình 5:** $AB = 2BO = 2BC = x$, $AM = AE = \dfrac{3x}{4}$, $r = AK = \dfrac{9x}{16} \approx 0{,}5625x$, sai số $\Delta r = 0{,}0017x$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/302/figures/hinh-thmm-4-cau-phuong-x.svg' | relative_url }}" alt="Hình 4: Dựng gần đúng cạnh hình vuông x">
  <figcaption>Hình 4</figcaption>
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/302/figures/hinh-thmm-5-cau-phuong-r.svg' | relative_url }}" alt="Hình 5: Dựng gần đúng bán kính r">
  <figcaption>Hình 5</figcaption>
</figure>

Các bạn được nhận tặng phẩm:
1. Trần Bình Minh (11A1, THPT chuyên Nguyễn Tất Thành, Yên Bái) đã nêu ra 8 cách dựng hình vuông và 7 cách dựng hình tròn.
2. Nguyễn Quang Đạt (A2, 2000–2003, THPT chuyên Nguyễn Tất Thành, Yên Bái).

*(Phi Phi)*
