---
layout: thtt_article
title: "Chọn ai, ai chọn, bây giờ chọn ai?"
slug: "14-chon-ai-ai-chon-bay-gio-chon-ai"
section: "Toán học & Đời sống"
author: "Phan Thanh Quang (Theo Benoit Rittaud trong Recherche số 1/2005)"
issue: 372
month: "06"
year: 2008
magazine_pages: "31"
pages: "31"
lang: vi
permalink: /thtt/372/14-chon-ai-ai-chon-bay-gio-chon-ai/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/372/photos/banner-doisong.webp' | relative_url }}" alt="Chuyên mục Toán học & Đời sống">
</figure>

Một giám đốc xí nghiệp muốn tuyển chọn một nhân viên mới trong số hàng trăm ứng cử viên. Ông ta phỏng vấn từng người một. Sau mỗi cuộc phỏng vấn ông ta có một và chỉ một trong hai lựa chọn:

1. Nhận người được phỏng vấn vào làm việc. Cuộc phỏng vấn chấm dứt, những người xếp hàng sau đó để được phỏng vấn có thể ra về.
2. Không nhận người được phỏng vấn. Người này ra về, không trở lại nữa. Người xếp hàng liền sau đó tiếp tục được phỏng vấn.

Chú ý là ông ta không được thay đổi ý kiến. Cái khó của ông giám đốc là ở chỗ: Nếu chấp nhận người đang phỏng vấn, thì biết đâu sẽ bỏ qua một người khác sau đó có khả năng tốt hơn? Còn nếu bỏ qua người đang phỏng vấn, thì liệu những người sau có ai bằng được người này không? Chọn sớm quá có thể "hớ", chọn muộn quá có thể "tuột"! Dừng lại ở đâu là tối ưu?

Năm 1960 Martin Gardner đã đưa ra bài toán này lần đầu tiên như là một "trò chơi toán học". Trong bài toán của Gardner đưa ra hồi đó, nếu có $100$ ứng cử viên, người ta đã chứng tỏ rằng nhà tuyển dụng nên bỏ qua $37$ trường hợp đầu tiên, mà chỉ chọn ứng cử viên đạt yêu cầu từ người thứ $38$ trở đi. Người ta nói rằng, một cách tổng quát, kích cỡ của mẫu đầu tiên chiếm tỉ lệ $0{,}37$ của tổng số. Chú ý rằng $0{,}37 \approx \dfrac{1}{e}$ ($e$ là cơ số của lôgarit tự nhiên).

Tất nhiên chiến thuật trên thất bại nếu để lọt mất người sáng giá nhất nằm trong số $37$ người bị bỏ rơi. Nhưng làm sao được, vì đây là vấn đề "khả năng cao nhất để tìm người sáng giá", chứ không phải "biện pháp tối ưu để tìm người sáng giá" trong số $100$ người! Có rất nhiều giải pháp đã được đưa ra, đặc biệt giải pháp trong đó người ta xét đến việc tối ưu hóa sự sắp xếp trung bình của ứng cử viên.

Các nhà nghiên cứu Thụy Điển Kimmo Eriksson và Pontus Strimling de Västerås, cũng như Jonas Sjöstrand ở Stockholm đã chú ý đến trường hợp có nhiều nhà tuyển chọn và các ứng cử viên có nhiều lựa chọn các ông chủ. Bằng cách gián tiếp, họ trình bày bài toán dưới dạng hôn nhân: Một số lớn nam và nữ gặp nhau từng cặp. Họ chọn nhau để sánh đôi (nam, nữ), người này chọn người kia để tiếp xúc; hợp thì thành đôi, không thì bỏ để chọn người khác. Mỗi người chỉ được chọn người khác $1$ lần, không được chọn đi rồi chọn lại. Giả sử mỗi người chỉ được chọn tối đa là $N$ người. Kết quả chính thức được các nhà nghiên cứu đưa ra là:

Nếu $N$ khá lớn, các thành viên hành động khôn ngoan nhất có thể được, và không phối hợp với nhau (không cho nhau biết ý kiến của mình về người khác), thì mỗi người có thể hi vọng kết hôn với người khác ở lượt người tiếp xúc thứ $m$ với $m \approx \sqrt{N}$. Thí dụ nếu số người có thể tiếp xúc là $50$, thì hi vọng cao nhất tìm được ý trung nhân ở người tiếp xúc thứ $7$.

Các tác giả cho rằng nếu các thành viên có hợp tác và bàn bạc với nhau thì con số $\sqrt{N}$ có thể rút xuống thấp hơn thành $\sqrt{\dfrac{27}{32}N}$. Nhưng khả năng phối hợp nhau rất khó, vì có những quyền lợi riêng đối chọi nhau, ai cũng muốn tìm người ưng ý nhất, không muốn người khác "phỗng" tay trên...

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/372/photos/illus-chon-ai.webp' | relative_url }}" alt="Minh họa bài Chọn ai, ai chọn, bây giờ chọn ai?">
</figure>

Tác giả bài viết này cũng không hiểu các nhà nghiên cứu lấy các số $\sqrt{N}$, $\sqrt{\dfrac{27}{32}N}$ ở đâu, nhưng cũng thuật lại để vui cùng bạn đọc.
