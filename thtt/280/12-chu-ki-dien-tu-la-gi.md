---
layout: thtt_article
title: "Chữ kí điện tử là gì?"
slug: "12-chu-ki-dien-tu-la-gi"
section: "Tin học"
author: "Vũ Đình Hòa (Viện Công nghệ thông tin)"
issue: 280
month: "10"
year: 2000
magazine_pages: "22"
pages: "22"
lang: vi
permalink: /thtt/280/12-chu-ki-dien-tu-la-gi/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/280/photos/banner-tin-hoc.webp' | relative_url }}" alt="Tin học">
</figure>

## 1. Chữ kí điện tử được công nhận chính thức!

Các bạn đều biết rằng trong đời sống hiếm thấy hai người có chữ kí giống hệt nhau. Muốn mạo chữ kí của một người nào đó là việc không dễ vì không đoán nổi chữ kí của họ được viết như thế nào. Ngay cả khi biết chữ kí của người khác cũng khó ai bắt chước kí giống hệt như chữ kí của họ. Vì những lí do đó, chữ kí được dùng vào việc bảo đảm lời cam kết sau mỗi đơn từ hoặc văn bản.

Khi thời đại kĩ nghệ thông tin bắt đầu với sự ra đời của máy tính điện tử thì văn bản mang tính pháp lí chỉ khi có chữ kí tay phía dưới. Nhưng nếu có theo dõi thông tin trên đài báo và tivi hẳn các bạn đều biết rằng Quốc hội Mỹ vừa chính thức phê chuẩn công nhận chữ kí điện tử trong việc mua bán từ xa qua mạng Internet. Có nghĩa là từ nay về sau, nếu bạn có xem được một quảng cáo bán hàng trên mạng Internet và nếu bạn điền tên tuổi của mình và điền chữ kí điện tử của mình vào cuối mẫu đơn mua hàng rồi gửi lại cho công ty bán hàng của Mỹ thì việc mua bán được coi như xảy ra. Nếu bạn từ chối và không trả tiền hàng do nhân viên của hãng đem tới hoặc được gửi qua bưu điện thì bạn có nguy cơ phải ra tòa và nộp phạt vì tội gian lận.

## 2. Cơn ác mộng có xảy ra?

Bạn nghĩ sao nếu sau một ngày làm việc mệt mỏi ở công sở hoặc ở trường về nhà thì bạn nhận được một kiện hàng, một mặt hàng nào đó mà bạn không bao giờ nghĩ tới chuyện mua nó, chẳng hạn một chiếc máy cày. Bạn càng lúng túng hơn vì trong hóa đơn kèm theo là một khoản tiền khủng khiếp mà bạn không có khả năng thanh toán. Sự việc sẽ làm bạn cảm thấy như rơi vào bẫy rất khó thoát khi biết trong trường hợp bạn từ chối và gửi trả lại kiện hàng thì sẽ phải thanh toán một khoản tiền phạt cùng với một lệ phí nhất định nào đó...

Phải chăng nếu chữ kí điện tử được công nhận thì có thể xảy ra rất nhiều nhầm lẫn hoặc những vụ việc bị lợi dụng hoặc bị mạo danh còn tồi tệ hơn thế nữa...

## 3. Sự thật về chữ kí điện tử

Những hình dung của bạn về hậu quả việc công nhận chữ kí điện tử có thể xảy ra thật nếu như không có sự giúp đỡ của những nhà toán học. Trước hết chữ kí điện tử không đơn giản là tên đánh máy của bạn trong văn bản. Để tránh sự lạm dụng cũng như mạo danh chữ kí điện tử, các nhà toán học đã nghĩ ra một biện pháp an toàn bảo đảm tính pháp lí cho chữ kí của bạn. Đó là biện pháp sử dụng phương pháp toán học của *mật mã khóa công khai* được đề xướng bởi ba nhà toán học Mỹ là Rivest, Shamir và Adlemann năm 1979. Theo phương pháp này, bạn phải thông báo cho công ty bán hàng một chìa khóa giải mã $e$ và một số nguyên $n$ bằng tích hai số nguyên tố $p$ và $q$ nào đó. Còn bạn giữ chìa khóa lập mã $d$. Tên của bạn được thay bằng một số $P$ thu được theo phương pháp thế mỗi chữ cái trong tên của bạn bằng số thứ tự của nó (gồm $2$ chữ số trong bảng chữ cái: $a$ được thay bằng $01$, $b$ bởi $02\dots$). Số $d$ và số $e$ được chọn có tính chất là
$$e \times d \equiv 1 \pmod{\varphi(n)}$$
ở đây $\varphi(n)$ là hàm số Ơle của $n$. Tên bạn được gửi đi dưới dạng bộ số $C = P^d \pmod{n}$. Người nhận được thư tín của bạn có thể nhanh chóng áp dụng công thức $P = C^e \pmod{n}$ để xác nhận được đây đúng là tên thật của bạn.

Với nguyên tắc tương tự, công ty bán hàng có thể giữ bí mật việc mua bán với bạn bằng cách dùng $e$ để mã hóa văn bản mua bán (mà bạn phải dùng $d$ để giải ra khi đọc).

Với giới hạn giải thích sơ lược nguyên tắc hoạt động của việc sử dụng chữ kí điện tử, bài viết này không thể đi sâu vào lí thuyết mật mã khóa công khai cũng như những nguyên lí toán học của lí thuyết độ phức tạp thuật toán để chứng minh rằng khi $p$ và $q$ được chọn đủ lớn thì thời gian tính toán phân tích được $n$ ra tích các số nguyên tố $p$ và $q$ về nguyên tắc không thực hiện được trong một đời người. Bạn thấy đấy, toán học cùng công nghệ thông tin đã làm nên một cuộc cách mạng trong thương mại, các văn bản pháp lí...
