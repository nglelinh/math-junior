---
layout: thtt_article
title: "Labyrinth – Một đề tài cũ đang trở thành vấn đề thời sự lớn"
slug: "02-labyrinth-mot-de-tai-cu-dang-tro-thanh-van-de-thoi-su-lon"
section: "Tìm hiểu sâu thêm"
author: "Vũ Đình Hòa"
issue: 149
month: "5–6"
year: 1986
magazine_pages: "2–5"
lang: vi
permalink: /thtt/149/02-labyrinth-mot-de-tai-cu-dang-tro-thanh-van-de-thoi-su-lon/
---

## 1. Mở đầu

Thông thường người ta hiểu mê đạo là một hệ thống các đường ngầm dưới đất, được nối với nhau nhằng nhịt và tỏa rất nhiều nhánh, nếu một người không quen thuộc nó bước vào sẽ nhanh chóng mất khả năng định hướng và không bao giờ tìm được đường ra.

Từ Labyrinth (mê đạo) có nguồn gốc trong những câu chuyện lịch sử Hy-Lạp. Theo truyền thuyết Hy-Lạp thì mê đạo đầu tiên được xây dựng trên đảo Kreta bởi ông tổ thợ xây và đồng thời là nhà phát minh Daedalus. Ở trong mê đạo này có một con quái vật nửa bò tót, nửa là người. Hằng năm nó bắt cống 7 cậu bé và 7 cô bé khỏe mạnh, xinh đẹp để ăn thịt. Hoàng tử Theseus đã vào được mê đạo, giết chết con quái vật và với một cuộn chỉ của cô gái Ariadne trao cho, hoàng tử Theseus đã tìm được đường ra khỏi mê đạo.

Chủ đề mê đạo hãy còn dư âm tới tận giờ, vì thế ta thường gặp các bài toán về mê đạo trong các sách toán, hoặc ở dạng toán học giải trí trên các báo chí...

Công trình đầu tiên về vấn đề mê đạo năm 1873 là của giáo sư Christian Wiener (1826 – 1896, giáo sư hình học xạ ảnh trường đại học kỹ thuật Karlsruhe). Cuối thế kỷ 19 tại Pháp vấn đề này được hai nhà toán học Trémaux và Tarry nghiên cứu. Những nghiên cứu này xoay quanh vấn đề tìm đường đi trên một đồ thị.

Những lời giải cổ điển này được lập thành chương trình máy tính bởi C. E. Shannon, nhà toán học đồng thời là kỹ sư người Mỹ (sinh năm 1916), một trong những người sáng lập ngành điều khiển học, người đã sáng tạo ra con chuột máy tìm được đường đi trong mê đạo (năm 1951). Thông qua công trình của mình Shannon đã gợi ý cho những nghiên cứu hiện đại về vấn đề mê đạo bằng công cụ của điều khiển học mà thực sự được tiến hành trên cả chiều sâu lẫn chiều rộng trong 15 năm gần đây.

Những nghiên cứu này có động lực thực tiễn và chứa đựng những ứng dụng quan trọng cho ngành điều khiển học. Vì thế, khả năng của một máy tính hoặc một người máy trong mê đạo sẽ là những cơ sở đánh giá năng lực của người máy và máy tính trong mối tác động qua lại với môi trường. Ngoài ra, những lời giải trong vấn đề mê đạo sẽ cho ta phương pháp được sử dụng có hiệu lực vào trong các thuật toán nhận dạng trên các đồ thị hoặc các vật mẫu và động chạm tới các vấn đề «xử lý» ảnh (ví dụ phân tích ảnh vệ tinh...).

## 2. Các vấn đề cơ bản

Cái gì là những vấn đề mà các nhà toán học quan tâm tới trong chủ đề mê đạo. Ta hãy xem vấn đề cơ bản nhất.

Vấn đề thứ nhất là từ một điểm tùy ý của mê đạo phải tìm được cửa ra. Bài toán này được đặt ra cho những người bị dẫn vào mê đạo không tự nguyện và bị bỏ mặc một mình ở đó. Cần lưu ý là người bị nhốt không được biết tý gì về cấu trúc xây dựng của mê đạo và chỉ có thể nhìn thấy một phần của đường hầm, hoặc các nhánh được phân rẽ của mê đạo tại khoảng cách gần. Vì không có một dữ kiện nào thêm, nên phương pháp dò tìm cửa hầm ở đây đòi hỏi phải là dùng được cho bất cứ một mê đạo có thể nào khác. Tóm lại, bài toán được phát biểu như sau:

**Bài toán chạy trốn:** Hãy đưa ra một phương pháp (một thuật toán, một chương trình máy tính...) để từ một điểm tùy ý của mê đạo ta đều có thể tìm được đường ra.

Phương pháp mà hoàng tử Theseus đã dùng có lẽ là như sau: «Người anh hùng của chúng ta đã giải bài toán bằng cách đem buộc một đầu sợi chỉ của cô gái Ariadne vào cửa mê đạo và đi vào, khi đi ra anh ta chỉ việc lần theo sợi chỉ là tìm được đường ra».

Khi giải thích như vậy là ta đã quên mất một điều quan trọng, nó chính là vấn đề thứ hai của ta: «làm thế nào mà hoàng tử Theseus có thể tìm đến được nơi ẩn nấp của con quái vật và không bị chạy luẩn quẩn trong mê đạo quá lâu (ví dụ là không bị sa vào tình trạng chạy theo một vòng tròn trong mê đạo), để vẫn còn sức giết chết con quái vật». Đó là bài toán khảo sát mê đạo: — cần tìm cho mọi mê đạo một phương pháp khảo sát khi không có một thông tin nào cho biết trước.

**Bài toán khảo sát:** Hãy đưa ra một phương pháp (một thuật toán, một chương trình...) để có thể tới được mọi điểm của mê đạo.

Ta có thể thấy ngay là giữa hai bài toán này có một mối quan hệ chặt chẽ. Mỗi lời giải của bài toán khảo sát cho ta một lời giải của bài toán chạy trốn: một thuật toán khảo sát được toàn bộ mê đạo sẽ dẫn ta tới cửa ra. Ngoài ra một cuộc chạy trốn có kết quả cũng góp phần khảo sát mê đạo vì không phải con đường nào cũng dẫn đến cửa.

Sau đây ta sẽ nghiên cứu bài toán khảo sát mê đạo vì mô hình toán của nó dễ giải thích hơn bài toán chạy trốn.

## 3. Khảo sát đồ thị hữu hạn

Ta hiểu một *đồ thị hữu hạn* là một hình tạo bởi một số hữu hạn các điểm (được gọi là *đỉnh*) và được nối với nhau bởi một số các cung (được gọi là *các cạnh*). Trên hình 1 và hình 2 ta có hai đồ thị khác nhau. Mỗi cạnh của đồ thị được bắt đầu và kết thúc tại 2 đỉnh nào đó và không chứa đỉnh nào khác ngoài đỉnh đầu và đỉnh cuối của nó. Đỉnh của đồ thị ứng với các ngã rẽ của các đường hầm hoặc các bãi cuối đường hầm, còn các cạnh của đồ thị chính là các đường hầm của mê đạo.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/149/figures/fig-02-h1.svg' | relative_url }}" alt="Hình 1: Đồ thị hữu hạn liên thông phẳng có khuyên">
  <figcaption>Hình 1</figcaption>
</figure>

Một đồ thị được gọi là liên thông nếu từ một đỉnh bất kỳ ta đi tới được đỉnh tùy ý khác của đồ thị qua một dãy (hữu hạn) các cạnh. Đây chính là điều kiện cần cho sự khảo sát được của mê đạo tương ứng với nó. Ví dụ trên hình 2 là một đồ thị không liên thông. Từ đỉnh $A$ của đồ thị này ta không thể tới được đỉnh $B$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/149/figures/fig-02-h2.svg' | relative_url }}" alt="Hình 2: Đồ thị không liên thông gồm hai thành phần chứa A và B">
  <figcaption>Hình 2</figcaption>
</figure>

Đồ thị trên hình 1 là một đồ thị liên thông. Ngoài ra nó còn là một đồ thị phẳng (các đỉnh và các cạnh của nó có thể biểu diễn được trên mặt phẳng mà các cạnh không giao nhau ngoài các đỉnh chung) nghĩa là một đồ thị hai chiều. Tính chất này thực ra không cần để bảo đảm cho tính sử dụng được của 2 phương pháp khảo sát sau đây.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/149/figures/fig-02-h3.svg' | relative_url }}" alt="Hình 3: Ví dụ về một đường Tarry xuất phát từ đỉnh S">
  <figcaption>Hình 3</figcaption>
</figure>

Ta hãy xem xét phương pháp của Tarry. Phương pháp này dễ mô tả hơn. Trong phương pháp này ta phải đánh dấu các đỉnh đã được đi qua trên các cạnh dẫn tới nó, nếu nó lần đầu tiên được đi qua. Ngoài ra còn phải nhận biết được là mỗi cạnh dẫn tới đỉnh ta vừa tới đã được đi qua hay chưa, và đã đi theo chiều nào rồi. Vì vậy ta sẽ dùng hai loại ký hiệu khác nhau để đánh dấu các cạnh.

### Thuật toán của Tarry

1. Từ đỉnh đang đứng ta đi tiếp trên cạnh mà chưa có dấu $(+)$ ở trên đầu xuất phát của cạnh đó. Trước khi đi vào cạnh đó thì ta đánh dấu $(+)$ vào đầu cạnh, tại đầu mà ta xuất phát. Chỉ khi nào mà tất cả mỗi cạnh đều mang dấu $(+)$ tại đầu ta xuất phát thì ta mới đi vào các cạnh có dấu $(\circ)$. Trước khi rời cạnh đang đi để vào đỉnh cuối của nó thì ta đánh dấu $(\circ)$ trong trường hợp trên các cạnh xuất phát từ đỉnh này chưa có cạnh nào được đánh dấu $(\circ)$.

2. Nếu tất cả các cạnh xuất phát từ đỉnh ta đang đứng đều mang dấu $(+)$ thì ta dừng lại.

Con đường đi tạo ra bởi thuật toán Tarry được gọi là *đường Tarry*. Trong một đồ thị hữu hạn liên thông thì mỗi đường Tarry sẽ kết thúc sau một số hữu hạn bước bởi điều kiện 2, và kết thúc tại đỉnh ta xuất phát. Theo thuật toán này ta sẽ đi qua mỗi cạnh của đồ thị đúng 2 lần, và mỗi lần theo một chiều khác nhau. Trong hình 3 là ví dụ về một đường Tarry. Trong hình 4 ta có một đường Tarry khác và các đỉnh được đánh dấu $(\circ)$ và $(+)$ tại các cạnh dẫn tới nó.

Các bạn hãy thử nghiệm thuật toán Tarry bằng cách kiểm nghiệm lại trên 2 ví dụ và hãy tự đánh dấu lấy các cạnh. Hãy thử lấy đỉnh xuất phát khác và kiểm nghiệm lại thuật toán. Cuối cùng các bạn hãy chọn lấy một mê đạo nào đó và biểu diễn thành đồ thị và thử nghiệm lại thuật toán một lần nữa. Ngoài ra ta còn có thể sử dụng ký hiệu $(\circ)$ làm bảng chỉ đường để từ một đỉnh tùy ý khác của đồ thị trở về đỉnh xuất phát mà không qua đỉnh nào quá 1 lần. Bạn đọc có thể kiểm tra bằng cách luôn đi ngược lại chiều dấu $(\circ)$.

Xin nhường cho bạn đọc chứng minh sự đúng đắn của thuật toán rằng, thuật toán luôn dẫn ta qua tất cả các cạnh của đồ thị liên thông và bao giờ cũng đưa ta về đỉnh xuất phát.

Thuật toán của Trémaux tương đối đặc biệt hơn của Tarry, nhưng mô tả phức tạp hơn.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/149/figures/fig-02-h4.svg' | relative_url }}" alt="Hình 4: Một đường Tarry khác với các dấu (o) và (+) tại các đầu cạnh">
  <figcaption>Hình 4</figcaption>
</figure>

### Thuật toán Trémaux

1. Hãy đi tùy ý sao cho tới một đỉnh mà ta đã tới, hoặc tới đỉnh chỉ có một cạnh. Hãy đi ngược trở lại về đỉnh xuất phát và hành động theo bước 2.

2. a) Nếu tại đỉnh xuất phát hãy còn cạnh chưa đi thì hãy đi theo cạnh đó như 1 chỉ dẫn.

   b) Nếu các cạnh đều đã đi qua, nhưng hãy còn có cạnh mới đi qua có một lần thì hãy bước vào và đi như 1 chỉ dẫn.

   c) Nếu các cạnh tại đỉnh xuất phát đã qua 2 lần thì kết thúc.

Phương pháp này đòi hỏi ta phải biết mỗi cạnh xuất phát từ đỉnh khởi đầu đã qua mấy lần, và cũng phải biết thứ tự đi qua của các cạnh. Một đường đi theo thuật toán Trémaux được gọi là một *đường Trémaux*. Có thể thấy mọi đường Trémaux đều là đường Tarry, nhưng ngược lại không đúng, ví dụ đường Tarry trong hình 4 không phải là đường Trémaux.

Vấn đề cổ điển về mê đạo đang là một đối tượng mới của toán học hiện đại mà nhiều phương pháp nghiên cứu của nó được áp dụng cho nhiều ngành toán học trẻ trung, hy vọng rằng có thể giới thiệu với bạn đọc trong dịp khác.
