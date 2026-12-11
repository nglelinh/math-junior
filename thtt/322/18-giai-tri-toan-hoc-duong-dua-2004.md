---
layout: thtt_article
title: "Giải trí toán học: Đường đua 2004 — Giải đáp «Di chuyển theo tọa độ»"
slug: "18-giai-tri-toan-hoc-duong-dua-2004"
section: "Giải trí toán học"
author: "Vũ Đô Quan, Vân Khanh"
issue: 322
month: "04"
year: 2004
magazine_pages: "Bìa 4, 25"
pages: "Bìa 4, 25"
lang: vi
permalink: /thtt/322/18-giai-tri-toan-hoc-duong-dua-2004/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/322/photos/banner-giai-tri.webp' | relative_url }}" alt="Chuyên mục Giải trí toán học">
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/322/photos/logo-40-nam-thtt.webp' | relative_url }}" alt="Biểu trưng kỉ niệm 40 năm Tạp chí Toán học và Tuổi trẻ (1964–2004)">
  <figcaption>Biểu trưng 40 năm Tạp chí Toán học và Tuổi trẻ (1964–2004)</figcaption>
</figure>

### ĐƯỜNG ĐUA 2004

Hai con đường song song với nhau, mỗi đường có $2004$ phiến đá lát dùng để đua ngựa. Từ phía Tây hai tráng sĩ cưỡi ngựa trắng nhằm phi về phía Đông. Từ phía Đông hai tráng sĩ cưỡi ngựa đen phi về phía Tây. Ngựa trắng và ngựa đen lần lượt thay nhau chạy, mỗi lần chỉ một con ngựa sẽ đi từ $1$ đến $10$ phiến đá ngay trước mặt trên con đường của mình. Nếu bên ngựa trắng đi trước, bạn có cách nào cho ngựa đen thắng nếu quy ước đến lượt không còn đường đi (gặp ngựa đối phương ngay trước mặt) là thua.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/322/figures/bia4-duong-dua-2004.svg' | relative_url }}" alt="Minh họa Đường đua 2004 gồm hai đường song song 2004 phiến đá">
  <figcaption>Đường đua 2004</figcaption>
</figure>

*VŨ ĐÔ QUAN*

### Giải đáp: DI CHUYỂN THEO TỌA ĐỘ

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/322/photos/bia4-di-chuyen-toa-do-thap.webp' | relative_url }}" alt="Hình tháp không gian với lộ trình từ A đến B trong bài Di chuyển theo tọa độ">
  <figcaption>Lộ trình từ A đến B trên hình tháp</figcaption>
</figure>

Để viết lệnh cho gọn ta kí hiệu Đông là Đ, Tây là T, Nam là N, Bắc là B, Thẳng là Th, Lên là L, Xuống là X, nếu không lên không xuống thì bỏ trống.

Lệnh đúng hướng dẫn đi từ $A$ đến $B$ như sau:
$$(\text{T, L}) \to (\text{TN, }) \to (\text{Th, L}) \to (\text{ĐB, }) \to (\text{Th, L}) \to (\text{Đ, L}) \to (\text{Đ, L}) \to (\text{ĐN, }) \to (\text{N, X}) \to (\text{N, X})$$
$$\to (\text{Th, X}) \to (\text{B, }) \to (\text{Th, L}) \to (\text{B, L}) \to (\text{B, L}) \to (\text{Th, X}) \to (\text{T, X}) \to (\text{Th, X}) \to (\text{T, X}) \to (\text{T, })$$
$$\to (\text{Th, L}) \to (\text{Th, L}) \to (\text{T, X}) \to (\text{TN, }) \to (\text{N, }) \to (\text{B, X}) \to (\text{B, L}) \to (\text{Th, L}) \to (\text{Đ, X}) \to (\text{T, })$$
$$\to (\text{Th, X}) \to (\text{N, X}) \to (\text{Th, X}) \to (\text{N, L}) \to (\text{Th, X}) \to (\text{Đ, X}) \to (\text{Đ, X}) \to (\text{Th, X}).$$

Để viết lệnh chuẩn xác các bạn cần chú ý các điều sau:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/322/figures/bia4-huong-thap.svg' | relative_url }}" alt="Sơ đồ xác định hướng Bắc, Nam, Đông, Tây khi nhìn hình tháp từ dưới lên trên">
  <figcaption>Sơ đồ các hướng của hình tháp nhìn từ dưới lên trên</figcaption>
</figure>

- Hình tháp được nhìn từ dưới lên trên nên các hướng được xác định phải như hình vẽ trên.
- Đường đi theo hướng mũi tên ở hình vẽ là (Thẳng, Lên).
- Đường đi giữa các quả cầu bằng nhau thì chỉ đổi hướng mà không lên, không xuống.
- Đường đi trong các mặt $ABFE, CDHG$ trên thực tế là hình thang gần như thẳng đứng nên chỉ có hướng Đông hoặc Tây, tương tự đường đi trong các mặt $BCGF, ADHE$ chỉ có hướng Bắc hoặc Nam, mà không có các hướng Đông Bắc, Đông Nam, Tây Bắc, Tây Nam. Tuy nhiên nếu lệnh là Đông mà các bạn ghi Đông Bắc hoặc Đông Nam thì chỉ là lệnh "thừa" vì người di chuyển cũng chỉ đi theo một hướng Đông mà thôi.

Rất tiếc rằng không có bạn nào giải đúng bài này. — *VÂN KHANH*
