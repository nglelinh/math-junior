---
layout: thtt_article
title: "Bài toán mạng tối ưu của Steiner"
slug: "10-bai-toan-mang-toi-uu-cua-steiner"
section: "Giới thiệu về Toán học cao cấp"
author: "Vũ Đình Hòa (GV Trường ĐHSP Hà Nội)"
issue: 331
month: "01"
year: 2005
magazine_pages: "24–26"
pages: "24–26"
lang: vi
permalink: /thtt/331/10-bai-toan-mang-toi-uu-cua-steiner/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/331/photos/banner-toan-hoc-cao-cap.webp' | relative_url }}" alt="Chuyên mục Giới thiệu về Toán học cao cấp">
</figure>

Vấn đề sau đây được Fermat, nhà toán học Pháp nổi tiếng, đề ra trong *Chuyên luận về tối thiểu và tối đa (Treatise on Minimal and Maximal)*, cụ thể là như sau: *"Cho trước ba điểm trong mặt phẳng. Hãy tìm điểm thứ tư (nếu có thể) sao cho tổng khoảng cách từ điểm này tới ba điểm cho trước là nhỏ nhất"*.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/331/figures/steiner-hinh-1.svg' | relative_url }}" alt="Hình 1 — Điểm Torricelli M của tam giác ABC">
  <figcaption>Hình 1: Điểm Torricelli của tam giác $ABC$</figcaption>
</figure>

Bài toán của Fermat được Torricelli, học trò của Galileo, giải vào quãng năm 1640. Điểm thứ tư cần tìm trong bài toán Fermat được mang tên là điểm Torricelli của tam giác tạo bởi ba điểm đã cho. Đó là điểm nhìn ba cạnh của tam giác tạo bởi ba điểm đã cho dưới cùng một góc $120^\circ$ nếu như tam giác tạo thành có ba góc nhỏ hơn $120^\circ$ (h. 1), và nó là đỉnh góc tù nếu như tam giác đó có một góc không nhỏ hơn $120^\circ$.

Sau hàng trăm năm, bài toán của Fermat được phát hiện lại trong một khía cạnh mới bởi nhiều nhà toán học khác. Người ta xét bài toán Fermat tổng quát như sau:

**Bài toán Fermat:** *Cho trước $n$ điểm ($n > 1$) trong mặt phẳng. Hãy tìm một điểm (nếu có thể) sao cho tổng khoảng cách từ điểm này tới các điểm cho trước là nhỏ nhất.*

Điểm cần tìm được gọi là điểm Torricelli của hệ $n$ điểm cho trước. Boltyanski, Scriba, Schreiber và Wesolowsky đã viết về lịch sử của bài toán Fermat. Vào thế kỉ XIX Stây-ne (Steiner) đã tổng quát bài toán của Fermat bằng cách yêu cầu xét một điểm cần tìm. Quãng 100 năm sau, Courant và Robbins đã ghi chú về bài toán tổng quát này như sau:

*"Một vấn đề rất giản đơn nhưng lại rất có tính kiến thiết được nêu ra bởi Jacob Steiner, một đại diện nổi tiếng của trường phái hình học Berlin, vào đầu thế kỉ 19. Ba làng $A, B$ và $C$ được nối với nhau bởi một hệ thống đường giao thông sao cho tổng độ dài của chúng là nhỏ nhất"*. Thực ra, ngay từ thời Gauss, người ta đã biết tới những loại bài toán kiểu như thế này. Trong một bức thư gửi cho một người bạn của mình tên là Schumacher, Gauss có viết:

*"Nếu đề cập tới vấn đề thiết kế một mạng giao thông tối ưu cho các đỉnh một tứ giác, thì ta gặp phải một bài toán thật sự thú vị, mà tôi đã biết tới nó khi phải thiết kế các tuyến đường sắt nối các thành phố Harburg, Bremen, Hannover và Braunschweig..."*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/331/figures/steiner-hinh-2.svg' | relative_url }}" alt="Hình 2 — Tuyến đường sắt tối ưu nối bốn thành phố Harburg, Bremen, Hannover, Braunschweig">
  <figcaption>Hình 2: Đường nét đậm là tuyến đường sắt tối ưu nối bốn thành phố của Đức</figcaption>
</figure>

Trong cuốn sách *Toán học là gì? (What is Mathematics?)* của Robbins và Courant xuất bản năm 1941, bài toán của Gauss được công bố dưới tên của Steiner.

**Bài toán Steiner:** *Cho trước $n$ điểm ($n > 1$) trên mặt phẳng, hãy tìm mạng giao thông gồm các đường nối các điểm này với nhau sao cho hai điểm bất kì có đường nối với nhau mà tổng độ dài các đường thẳng của mạng là nhỏ nhất.*

Bài toán của Steiner với tập hợp gồm 3 điểm cho trước chính là một trường hợp riêng của bài toán Fermat. Thế nhưng, với tập hợp có 4 điểm, ta thấy rằng bài toán Steiner không còn là bài toán Fermat nữa mà nó có một màu sắc hoàn toàn khác.

Chính Robbins và Courant cũng không hề đề cập tới bài toán Fermat như trường hợp riêng của bài toán Steiner với $n = 3$, cũng như không đề cập gì tới bài toán của Gauss khi $n = 4$. Cũng do sự hấp dẫn và sự phổ cập của cuốn sách của họ, mà bài toán được đặt ra thật sự trở thành *"Vấn đề Steiner"* và mối quan tâm tới bài toán này được thổi bùng lên.

Bài toán mà Gauss đặt ra cho hệ thống tuyến đường sắt nối các thành phố Harburg, Bremen, Hannover và Braunschweig được một kĩ sư người Đức tên là Bopp giải quyết một cách triệt để. Trong hình 2, chúng ta đã thấy lời giải của bài toán này. Hệ thống đường sắt tối ưu được bổ sung thêm một điểm, điểm Torricelli của tam giác với ba đỉnh là ba thành phố Harburg, Bremen, Hannover, còn Braunschweig được nối với Hannover bởi một tuyến đường sắt chạy thẳng.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/331/figures/steiner-hinh-3.svg' | relative_url }}" alt="Hình 3 — Mạng tối ưu nối 4 đỉnh hình vuông ABCD">
  <figcaption>Hình 3: Đường nét đậm là mạng tối ưu nối 4 đỉnh hình vuông</figcaption>
</figure>

Tuy nhiên, trong trường hợp 4 điểm cho trước là đỉnh của một hình vuông, thì mạng tối ưu của bài toán Steiner lại khác. Trong hình 3, chúng ta thấy một mạng tối ưu (không kể việc quay quanh tâm hình vuông một góc $90^\circ$) gồm các đoạn thẳng $MA, MB, NC, ND, MN$ nối bốn đỉnh hình vuông với hai điểm Torricelli $M$ và $N$ của hai tam giác $ABE$ và $CDE$ (tạo bởi 2 đỉnh và tâm của hình vuông). Nói chung, bài toán Steiner là một bài toán khó.

Vào năm 1961, Melzak là người đầu tiên đã nêu lên những tính chất cơ sở để xác định mạng giao thông tối ưu cho bài toán Steiner $n$ điểm bất kì. Một tổng quan về bài toán Steiner trên mặt phẳng Euclide được đưa ra bởi Gilbert và Pollak trong năm 1968.

Điều bất ngờ nhất khi giải bài toán Steiner là hình học thuần túy không giúp giải quyết triệt để bài toán này mà chúng ta phải sử dụng tới một mô hình toán học khác: *lý thuyết graph* (cũng có người gọi là *lí thuyết đồ thị*).

Một graph được hiểu là một bộ gồm hai tập hợp: tập hợp đỉnh và tập hợp các cạnh nối chúng. Graph thường được biểu diễn trên mặt phẳng bằng cách coi mỗi đỉnh là một điểm của mặt phẳng và cạnh là các đoạn thẳng hoặc các đường liên tục nối các điểm đó. Từ vài trăm năm trước đây người ta đã biết tới những vấn đề của lí thuyết graph. Chúng được gắn với các tên tuổi lớn như Euler, Gauss, Hamilton... Chẳng hạn, ngay từ năm 1736, Euler đã giải quyết bài toán 7 cây cầu ở thành phố Königsberg.

**Ví dụ 1.** Người dân ở thành phố Königsberg đặt câu hỏi: *"Liệu có thể đi qua bảy cây cầu của thành phố (xem hình 4) sao cho mỗi cây cầu chỉ được đi qua đúng một lần mà không đi lặp lại đoạn đường nào hay không?"*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/331/figures/steiner-hinh-4.svg' | relative_url }}" alt="Hình 4 — Bảy cây cầu ở thành phố Königsberg và biểu diễn graph của nó">
  <figcaption>Hình 4: Bảy cây cầu ở thành phố Königsberg và biểu diễn graph của nó</figcaption>
</figure>

Một trong những loại graph đặc biệt có nhiều ứng dụng nhất trong khoa học kĩ thuật cũng như trong đời sống được gọi là *cây*. Cây là một graph mà từ một đỉnh tùy ý chỉ có một cách đi duy nhất theo cạnh của cây để tới một đỉnh khác của cây.

**Ví dụ 2.** *Sơ đồ mạng cung cấp điện là cây (h. 5).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/331/figures/steiner-hinh-5.svg' | relative_url }}" alt="Hình 5 — Ba cây khác nhau">
  <figcaption>Hình 5: Ba cây khác nhau</figcaption>
</figure>

Với những kiến thức về cây, chúng ta có thể giải quyết triệt để bài toán Steiner nói trên. Chúc các bạn có thể tự mình chứng minh bài toán của Torricelli và xác định mạng tối ưu nối 4 đỉnh của một hình vuông cho trước.

Bài toán Steiner là một trong những vấn đề quan trọng của toán học hiện đại. Hiện nay tuy đã có tới 10.000 công trình viết về nó nhưng nó vẫn còn là một vấn đề thời sự.

Bạn có thể xem thêm về vấn đề này tại *Lí thuyết đồ thị và ứng dụng* của Claude Berge, dịch giả Nguyễn Hữu Nguyên, Nguyễn Văn Vy, *Một số kiến thức cơ sở về graph hữu hạn*, NXB Giáo dục tại Đà Nẵng, *Định lí và vấn đề về đồ thị hữu hạn*, NXB Giáo dục Hà Nội của tác giả Vũ Đình Hòa và bài *Mạng đường tối ưu*, Tuyển tập 30 năm TC THTT trang 382–386.
