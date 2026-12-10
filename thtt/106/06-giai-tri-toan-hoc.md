---
layout: thtt_article
title: "Giải đáp bài «Xây nhà máy ở đâu?»"
slug: "06-giai-tri-toan-hoc"
section: "Giải trí toán học"
issue: 106
month: 1
year: 1979
magazine_pages: "16"
lang: vi
permalink: /thtt/106/06-giai-tri-toan-hoc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/106/photos/header-giai-tri.webp' | relative_url }}" alt="Măng-sét Giải trí toán học">
</figure>

Nói chung để giải bài toán thuộc loại này ta phải biết được chi phí vận chuyển một tấn hàng hóa trên từng đoạn đường. Trên cơ sở đó mới có thể tính toán tại từng địa điểm, so sánh với nhau sẽ tìm được địa điểm lợi nhất (địa điểm mà xây nhà máy tại đó sẽ có chi phí vận chuyển hàng tháng là ít nhất). Bài toán này là một trường hợp đặc biệt: trong khu vực dân cư có đoạn đường $HL$ giống như một cái cầu (bỏ đoạn đường $HL$ đi thì khu vực bị tách hẳn làm hai), đồng thời hàng hóa mỗi bên cầu xấp xỉ một nửa tổng khối lượng hàng hóa. Ta đi vào việc giải bài toán.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/106/figures/fig-nha-may.svg' | relative_url }}" alt="Sơ đồ mạng lưới khu dân cư chia làm 2 khu vực I và II nối qua cầu HL">
  <figcaption>Sơ đồ khu dân cư chia thành khu vực (I) và khu vực (II) qua cầu HL</figcaption>
</figure>

Với điều kiện đã cho: xét một đoạn đường nào đó thì chi phí vận chuyển một tấn hàng hóa bất kỳ theo chiều bất kỳ là như nhau, do đó, để dễ lý luận, *ta có thể coi tất cả hàng hóa đều được vận chuyển theo chiều về nhà máy.*

Ta chia khu dân cư thành hai khu vực như hình vẽ.

1) Chứng minh nếu địa điểm lợi nhất nằm ở khu vực II thì nó phải là địa điểm $L$; nếu địa điểm lợi nhất nằm ở khu vực I thì nó phải là địa điểm $H$.

Thật vậy, tổng hàng hóa ở khu vực I là $160$ tấn cộng với hàng ở $L$ $20$ tấn thành $180$ tấn, lớn hơn nửa tổng hàng hóa ($340$ tấn). Như vậy nếu nhà máy đặt ở địa điểm khác, chẳng hạn địa điểm $M$, thì khi chuyển nhà máy về $L$ sẽ bớt được chi phí vận chuyển $180$ tấn hàng hóa từ $L$ đến $M$ trong khi đó tăng thêm cùng lắm là chi phí vận chuyển $160$ tấn hàng hóa từ $M$ đến $L$ (nếu hàng ở $N$ và $O$ chuyển đến $L$ không qua $M$ tốn chi phí ít hơn khi chuyển qua $M$ thì còn lợi nhiều hơn nữa). Như vậy rõ ràng $L$ là địa điểm lợi nhất của khu vực II.

Chứng minh tương tự ta có $H$ là địa điểm lợi nhất của khu vực I.

2) Chỉ còn phải so sánh $H$ và $L$.

Ta nhận thấy rằng dù nhà máy đặt ở $H$ hay ở $L$ thì tất cả hàng hóa cũng đều phải qua hai địa điểm này. Vì vậy dù nhà máy đặt ở $H$ hay ở $L$ thì việc vận chuyển hàng hóa trên tất cả các đoạn đường trừ đoạn $HL$ là hoàn toàn không thay đổi. Như vậy chỉ cần phải xét trên đoạn đường $HL$ là so sánh được.

Nếu nhà máy đặt ở $H$ thì trên đoạn $HL$ hàng tháng phải có $180$ tấn hàng hóa (của khu vực II) chuyển qua. Nếu nhà máy đặt ở $L$ thì trên đoạn $HL$ hàng tháng chỉ có $160$ tấn hàng hóa (của khu vực I) chuyển qua.

Vậy $L$ là địa điểm lợi nhất, tức là nếu xây nhà máy tại $L$ thì tổng chi phí vận chuyển hàng hóa hàng tháng là ít nhất.
