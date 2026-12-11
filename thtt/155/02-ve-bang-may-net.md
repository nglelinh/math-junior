---
layout: thtt_article
title: "Vẽ bằng mấy nét"
slug: "02-ve-bang-may-net"
section: "Giải đáp thắc mắc"
author: "Vũ Đình Hòa"
issue: 155
month: "5–6"
year: 1987
magazine_pages: "4"
lang: vi
permalink: /thtt/155/02-ve-bang-may-net/
---

Vừa qua tòa soạn báo *«Toán học và tuổi trẻ»* nhận được thư của tập thể chiến sĩ hòm thư 6B – 404 (Nghệ Tĩnh) hỏi rằng: *Cần bao nhiêu đường một nét để vẽ được hình sau:*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/155/figures/fig-06-ve-bang-may-net.svg' | relative_url }}" alt="Hình 1: Lưới ô vuông 4x4 kèm các đường chéo chính và hình thoi nối trung điểm các cạnh">
  <figcaption>Hình 1</figcaption>
</figure>

Về nguyên tắc lời giải bài toán này không khác lời giải bài toán 7 chiếc cầu ở thành Kơnigsberg, một bài toán được Ơle giải quyết ở thế kỷ 18.

Trước hết ta phân loại các đỉnh của hình ra làm 2 loại, loại *đỉnh lẻ* và loại *đỉnh chẵn*.

Đỉnh lẻ là các đỉnh có một số lẻ đoạn xuất phát từ nó, và đỉnh chẵn là các đỉnh còn lại. Nếu vẽ một đường một nét không khép kín (tức là đỉnh đầu và đỉnh cuối phân biệt nhau) và tách nó ra khỏi hình, thì tính chẵn lẻ của 2 đỉnh đầu mút của đường thay đổi còn của các đỉnh khác được giữ nguyên. Từ đó suy ra nếu có thể vẽ hình 1 bằng các đường một nét thì ta cần ít nhất là 8 đường một nét như vậy. Ngoài ra các bạn có thể thấy rằng quả thật có thể vẽ được hình 1 bằng 8 đường một nét. Bằng lập luận tương tự ta thấy hiển nhiên:

**Định lý 1:** *Nếu một hình có $2n$ đỉnh lẻ thì cần không ít hơn $n$ đường một nét để vẽ nó.*

Câu hỏi được đặt ra là liệu có thể vẽ một hình có $2n$ đỉnh lẻ bằng đúng $n$ đường một nét không? Điều đó dễ dàng chuyển về câu hỏi tương đương rằng: liệu một hình không có đỉnh lẻ nào và liên thông (tức là từ một đỉnh có thể tới tất cả các đỉnh khác) có thể vẽ bằng một đường một nét khép kín không (bằng cách thêm vào giữa một cặp đỉnh lẻ một cạnh mới nối chúng)? Câu trả lời trong trường hợp này là có:

**Định lý 2:** *Mọi hình liên thông và không có đỉnh lẻ nào đều có thể vẽ được bằng đường một nét khép kín.*

Ta chứng minh định lý này bằng cách sử dụng nguyên lý cực đại. Từ giả thiết liên thông ta suy ra tồn tại những đường một nét khép kín (không nhất thiết phải chứa tất cả các cạnh của hình). Bởi vì nếu xuất phát từ một đỉnh nào đó và đi theo các cạnh tới các đỉnh khác thì nhất định có lúc ta tới một đỉnh đã đi qua (nếu không thì đỉnh cuối cùng có đúng 1 cạnh xuất phát). Trong tất cả các đường một nét khép kín ta xét đường có nhiều cạnh nhất.

Bạn đọc có thể chứng minh dễ dàng rằng khi đó đường một nét này chứa tất cả các cạnh của hình. Để có thể chứng minh tiếp, các bạn tham khảo thêm lời giải bài toán 9/138 đăng trên tờ số 1/1985 báo *«Toán học và tuổi trẻ»*.

Tất nhiên có bạn sẽ hỏi «Vậy với những hình có $2n + 1$ đỉnh lẻ thì sao?». Xin nhường cho các bạn chứng minh rằng mọi hình đều chỉ có một số chẵn đỉnh lẻ mà thôi.
