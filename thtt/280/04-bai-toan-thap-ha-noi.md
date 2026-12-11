---
layout: thtt_article
title: "Bài toán Tháp Hà Nội"
slug: "04-bai-toan-thap-ha-noi"
section: "Kỉ niệm 990 năm Thăng Long – Hà Nội"
author: "Phạm Trà Ân (Viện Toán học)"
issue: 280
month: "10"
year: 2000
magazine_pages: "4"
pages: "4"
lang: vi
permalink: /thtt/280/04-bai-toan-thap-ha-noi/
---

Trong các sách báo về Toán và Tin học có một bài toán mang tên «Bài toán tháp Hà Nội» như sau:

Có $n$ đĩa kích thước nhỏ dần xếp chồng lên nhau ở cọc $A$, đĩa lớn ở dưới, nhỏ ở trên. Hãy tìm cách chuyển chồng đĩa này sang cọc $C$ sao cho:
1. Mỗi lần chỉ chuyển $1$ đĩa từ cọc này sang cọc khác và được dùng cọc $B$ làm cọc trung gian;
2. Không được xếp đĩa lớn lên trên đĩa nhỏ.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/280/figures/fig-04-thap-ha-noi.svg' | relative_url }}" alt="Sơ đồ bài toán Tháp Hà Nội với n đĩa và bước chuyển đệ quy">
</figure>

Nếu $n = 1$ và $n = 2$ thì giải dễ dàng. Giả sử ta đã biết cách giải bài toán với $n - 1$ đĩa. Khi đó ta giải bài toán cho $n$ đĩa như sau:
- Chuyển $n - 1$ đĩa trên cùng từ $A$ sang $B$ (theo giả thiết đã biết cách giải).
- Chuyển đĩa thứ $n$ từ $A$ sang $C$ (bài toán $1$ đĩa).
- Chuyển $n - 1$ đĩa từ $B$ sang $C$ (theo giả thiết đã biết).

Như vậy cách giải bài $n$ đĩa được quy về giải bài $n - 1$ đĩa và bài $1$ đĩa. Cách giải như vậy được gọi là *thuật giải đệ quy* đã biết từ lâu. Tư duy này ngắn gọn, hiệu quả nhưng để các phần mềm tin học hiểu và thực hiện thì các ngôn ngữ lập trình Pascal, C trở lên mới có khả năng.

Kí hiệu $L(n)$ là số lần chuyển đĩa trong bài $n$ đĩa. Ta có:
$$L(1) = 1; \qquad L(2) = 3;$$
$$L(n) = L(n - 1) + L(1) + L(n - 1) = 2L(n - 1) + 1.$$
Ta dự đoán $L(n) = 2^n - 1$. Bạn đọc tự chứng minh dự đoán trên bằng quy nạp.

Giả sử mỗi lần chuyển $1$ đĩa là $1$ giây. Vậy nếu có $64$ đĩa thời gian cần là $2^{64} - 1 = 18\,446\,744\,073\,703\,551\,615 \text{ giây} \approx 50 \text{ tỉ năm}$. Nếu ta dùng một chương trình đệ quy thực hiện với máy tính $1\,000\,000$ phép toán/giây thì thời gian chạy máy là:
$$(2^{64} - 1) \times \frac{1}{10^6} \text{ giây} \approx 50\,000 \text{ năm (!)}$$

Vậy là bài toán này vượt quá khả năng thực tế của máy, là bài toán «bất trị». Bài toán Tháp Hà Nội có vai trò quan trọng trong Toán và Tin học hiện đại. Cùng với sự xuất hiện của máy tính, bài toán hồi sinh. Nhà toán học Pháp Lucat (Lucas) đã nêu ra «bài toán tháp Hà Nội» từ năm 1883. Có tài liệu cho rằng bài toán này xuất phát từ việc xây dựng đền thờ ở Ấn Độ. Có người cho là nhà toán học nước ngoài nào đó đến thăm Việt Nam, ngắm cảnh Hồ Gươm và bị quyến rũ bởi vẻ đẹp của Tháp Rùa nên đã đặt tên là *Bài toán tháp Hà Nội*. Trò chơi mang tên Tháp Hà Nội đã đi vào các sách toán ở nhiều nước.
