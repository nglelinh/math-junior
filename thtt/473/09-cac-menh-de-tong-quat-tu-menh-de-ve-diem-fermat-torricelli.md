---
layout: thtt_article
title: "Các mệnh đề tổng quát từ mệnh đề về điểm Fermat – Torricelli"
slug: 09-cac-menh-de-tong-quat-tu-menh-de-ve-diem-fermat-torricelli
section: "Diễn đàn dạy học Toán"
author: "Đào Tam (GV Khoa Toán, ĐH Vinh)"
issue: 473
month: "11"
year: 2016
magazine_pages: "27–28"
pages: [29, 30]
lang: vi
permalink: /thtt/473/09-cac-menh-de-tong-quat-tu-menh-de-ve-diem-fermat-torricelli/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/473/photos/header-dien-dan-day-hoc.webp' | relative_url }}" alt="Chuyên mục Diễn đàn dạy học Toán">
</figure>

## 1. Mở đầu

Trên Tạp chí Toán học &amp; Tuổi trẻ (số 420 tháng 6 năm 2012; trang 10) đã giới thiệu bài viết của tác giả Phạm Huy Hoàng với nội dung: Khai thác các tính chất của điểm FERMAT – TORRICELLI gắn với mệnh đề sau: *"Nếu về phía ngoài tam giác $ABC$ dựng ba tam giác đều $BCA_1; CAB_1; ABC_1$ thì ba đường thẳng $AA_1; BB_1; CC_1$ đồng quy tại một điểm"* [1].

Trong bài viết này chúng tôi trình bày một số hướng tổng quát mệnh đề [1].

Để tổng quát một mệnh đề toán học hay một bài toán nhiều khi phải tiến hành theo trình tự các bước:
- Thay giả thiết trong mệnh đề hay bài toán xuất phát bằng một giả thiết tổng quát hơn.
- Dự đoán kết luận mới.
- Chọn công cụ chứng minh tương thích với giả thiết và kết quả dự đoán.

Thực hiện xong các bước trên ta chứng minh được mệnh đề hay bài toán để có kết quả mới.

## 2. Nội dung

Công cụ sử dụng cho việc tổng quát mệnh đề [1] là các tính chất của phép quay xung quanh một điểm trong mặt phẳng và phép đồng dạng quay, thể hiện qua các mệnh đề sau:

**Mệnh đề 2.1.** *Nếu đường thẳng $a'$ là ảnh của đường thẳng $a$ qua phép quay tâm $O$ góc $\alpha$, với $0 \le \alpha \le \dfrac{\pi}{2}$ thì góc giữa đường thẳng $a$ và $a'$ bằng $\alpha$.*

Thật vậy, gọi $H$ là hình chiếu của tâm $O$ của phép quay lên đường thẳng $a$. Khi đó qua phép quay $Q(O; \alpha)$ ảnh của $O$ là chính nó; ảnh của $H$ là $H'$ (h.1). Từ đó suy ra ảnh của $OH$ là $OH'$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/473/figures/fermat-h1.svg' | relative_url }}" alt="Hình 1 — Phép quay tâm O góc alpha biến đường thẳng a thành a'">
  <figcaption>Hình 1</figcaption>
</figure>

Vì phép quay bảo toàn góc giữa hai đường thẳng và vì $OH \perp a$ nên $OH' \perp a'$. Giả sử đường thẳng $a$ cắt $a'$ tại $I$. Khi đó tứ giác $OHIH'$ nội tiếp. Suy ra góc giữa $a$ và $a'$ bằng $\alpha$.

*Chú ý.* Nếu góc quay lấy theo chiều âm thì góc giữa $a$ và $a'$ bằng $|\alpha|$; $0 \le |\alpha| \le \dfrac{\pi}{2}$.

Ta ký hiệu $Đ(O; \alpha; k)$ là phép đồng dạng quay (tích giao hoán được của phép quay $Q(O; \alpha)$ và phép vị tự $V(O; k)$).

**Mệnh đề 2.2.** *Nếu $a'$ là ảnh của đường thẳng $a$ qua phép $Đ(O; \alpha; k)$ với $0 \le \alpha \le \dfrac{\pi}{2}$ thì góc giữa hai đường thẳng $a$ và $a'$ bằng $\alpha$.*

Trong mệnh đề [1] giả thiết đã cho là các tam giác $BCA_1; CAB_1; ABC_1$ đều. Vì mọi cặp tam giác đều thì đồng dạng với nhau và mỗi tam giác đều là trường hợp đặc biệt của tam giác cân. Từ đó chúng ta có hai hướng tổng quát mệnh đề [1].

### Hướng 1
Ta có mệnh đề mới tổng quát của [1]:

**Mệnh đề 2.3.** *Nếu về phía ngoài tam giác $ABC$ người ta dựng các tam giác cân $ABC_1; A_1BC; AB_1C$ đồng dạng, lần lượt có các góc ở đỉnh $\widehat{BAC_1} = \widehat{BA_1C} = \widehat{B_1AC} = \alpha$; $0 < \alpha \le \dfrac{\pi}{2}$ thì các đường thẳng $AA_1; BB_1; CC_1$ đồng quy tại điểm $I$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/473/figures/fermat-h2.svg' | relative_url }}" alt="Hình 2 — Ba tam giác cân đồng dạng dựng ra ngoài tam giác ABC">
  <figcaption>Hình 2</figcaption>
</figure>

**Chứng minh.** (h.2) Gọi $I = BB_1 \cap CC_1$, ta lập luận chứng tỏ ba điểm $A; I; A_1$ thẳng hàng. Thật vậy, thực hiện phép quay $Q(A; \alpha)$. Khi đó $B$ là ảnh của $C_1$ và $B_1$ là ảnh của $C$. Từ đó đường thẳng $C_1C$ có ảnh là $BB_1$. Theo mệnh đề 2.1, $\widehat{BIC_1} = \alpha$. Từ đó tứ giác $BIAC_1$ nội tiếp trong một đường tròn và $\widehat{AIC_1} = \widehat{C_1BA} = \dfrac{\pi - \alpha}{2}$. Lại có $\widehat{BIC} = \pi - \alpha$ nên tứ giác $BICA_1$ nội tiếp. Từ đó $\widehat{BIA_1} = \widehat{BCA_1} = \dfrac{\pi - \alpha}{2}$. Vậy

$$\widehat{AIC_1} + \widehat{C_1IB} + \widehat{BIA_1} = \frac{\pi - \alpha}{2} + \alpha + \frac{\pi - \alpha}{2} = \pi.$$

Suy ra ba điểm $A; I; A_1$ thẳng hàng. Dễ dàng kiểm tra: $\widehat{AIB} = \dfrac{\pi}{2} + \dfrac{\alpha}{2} = \widehat{AIC}$; $\widehat{BIC} = \pi - \alpha$. Trong trường hợp đặc biệt nếu $\alpha = 60^\circ$ thì $\widehat{AIB} = \widehat{BIC} = \widehat{CIA} = 120^\circ$. Khi đó $I$ chính là điểm FERMAT – TORRICELLI.

### Hướng 2
Do mọi cặp tam giác đều thì đồng dạng với nhau nên ta có mệnh đề 2.4, khái quát của mệnh đề [1] như sau:

**Mệnh đề 2.4.** *Nếu về phía ngoài tam giác $ABC$ người ta dựng các tam giác $AC'B; ACB'; A'CB$ đôi một đồng dạng với nhau và thỏa mãn $\widehat{BAC'} = \widehat{B'AC} = \widehat{BA'C} = \alpha$; $0 < \alpha \le \dfrac{\pi}{2}$ thì các đường thẳng $AA'; BB'; CC'$ đồng quy tại điểm $I$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/473/figures/fermat-h3.svg' | relative_url }}" alt="Hình 3 — Ba tam giác đồng dạng dựng ra ngoài tam giác ABC">
  <figcaption>Hình 3</figcaption>
</figure>

**Chứng minh.** (h.3) Thực hiện phép đồng dạng quay $Đ\left(A; \alpha; \dfrac{AB}{AC'} = k\right)$. Qua phép đồng dạng $Đ(A; \alpha; k)$ ảnh của $C'$ là $B$; ảnh của $C$ là $B'$. Khi đó $BB'$ là ảnh của đường thẳng $C'C$ qua phép đồng dạng nói trên. Từ đó góc giữa $CC'$ và $BB'$ bằng $\alpha$. Giả sử $CC'$ cắt $BB'$ tại $I$ và góc $\widehat{C'BA} = \widehat{CBA'} = \widehat{CB'A} = \beta$. Khi đó tứ giác $AIBC'$ là tứ giác nội tiếp nên $\widehat{C'IA} = \beta$. Từ đó $\widehat{BIA} = \alpha + \beta$. Để chứng minh ba điểm $A; I; A'$ thẳng hàng ta lập luận chứng tỏ $\widehat{BIA'} = \pi - (\alpha + \beta)$. Thật vậy, từ $\widehat{BIC} + \widehat{BA'C} = (\pi - \alpha) + \alpha = \pi \Rightarrow BICA'$ là tứ giác nội tiếp. Từ đó $\widehat{BIA'} = \widehat{A'CB} = \pi - (\alpha + \beta)$.

Bạn đọc có thể kiểm tra trực tiếp: Nếu $\alpha = \beta = 60^\circ$ thì $I$ trùng với điểm FERMAT – TORRICELLI và phép đồng dạng quay suy biến thành phép quay $Q(O; 60^\circ)$.

## 3. Kết luận

Bạn đọc có thể tìm thấy nhiều mệnh đề, bài toán trong Tạp chí Toán học Tuổi trẻ còn ở dạng mở, việc tìm tòi phát hiện để tổng quát hóa các bài toán, các mệnh đề sẽ bổ ích cho việc tự bồi dưỡng năng lực phát hiện và giải quyết vấn đề, năng lực này đang được quan tâm trong đổi mới giáo dục toán học hiện nay.
