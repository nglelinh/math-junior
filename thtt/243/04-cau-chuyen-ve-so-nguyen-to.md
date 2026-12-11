---
layout: thtt_article
title: "Câu chuyện về số nguyên tố"
slug: "04-cau-chuyen-ve-so-nguyen-to"
section: "Chuyên đề toán học"
author: "Nguyễn Hữu Việt Hưng (Hà Nội)"
issue: 243
month: "09"
year: 1997
magazine_pages: "11–12"
pages: "11–12"
lang: vi
permalink: /thtt/243/04-cau-chuyen-ve-so-nguyen-to/
---

Bất cứ một học sinh trung học phổ thông nào cũng biết định nghĩa của số nguyên tố. Đó là một trong những đối tượng cổ điển nhất của toán học, đã được nghiên cứu có hệ thống từ thời cổ Hy Lạp. Trải qua mấy ngàn năm, cho tới tận ngày nay, những bài toán về số nguyên tố luôn luôn nằm trong số những vấn đề hiện đại và nan giải nhất của toán học.

Có lẽ một hiện tượng như thế rất ít xảy ra trong toán học nói riêng, và trong văn hóa nói chung. Nếu cần một hình ảnh thì ta có thể ví số nguyên tố với thơ lục bát trong văn học Việt Nam. (Dù rằng sự ví von nào cũng đều khập khiễng.) Ở nước ta, từ cổ chí kim, từ thành thị tới thôn quê, ai ai cũng có thể làm một câu thơ lục bát. Thế nhưng, rất ít nhà thơ đủ can đảm thử sức với thể thơ này. Và số người thành danh với nó lại càng cực kì ít ỏi. Theo vốn hiểu biết có nhiều khiếm khuyết của mình, tôi chỉ có thể kể tên được vài người: Nguyễn Du, Tản Đà, Nguyễn Bính, Tố Hữu, Nguyễn Duy...

Tôi còn nhớ, hồi học phổ thông tôi đã ngỡ ngàng nhường nào trước vẻ đẹp của định lý: *"Có vô số các số nguyên tố"*. Tôi cũng đã sửng sốt vì phép chứng minh định lý này rất đơn giản. Xin được nhắc lại chứng minh đó ở đây.

Giả sử phản chứng chỉ có một số hữu hạn các số nguyên tố, ký hiệu là $p_1, \dots, p_n$. Khi đó $p = p_1 \dots p_n + 1$ không chia hết cho bất kỳ số nguyên tố $p_i$ nào. Do đó $p$ phải là một số nguyên tố. Nhưng $p$ không nằm trong danh sách tất cả các số nguyên tố nói trên. Điều vô lý này bác bỏ giả thiết phản chứng.

Từ xưa con người đã có nhu cầu "biểu diễn" tất cả các số nguyên tố. Về nguyên tắc, để thử xem số tự nhiên $n$ có phải là một số nguyên tố hay không, ta có thể dùng định nghĩa: *$n$ là một số nguyên tố nếu nó lớn hơn $1$ và không có ước số nào khác $1$ và chính nó*. Cải tiến hơn một chút, để thu được tất cả các số nguyên tố, về nguyên tắc người ta có thể dùng cái sàng Eratosthène (Ơratôxten) như sau. Hãy viết các số nguyên dương thành một dãy: $1, 2, 3, 4, \dots$ Bước 1, xóa đi số $1$. Bước 2, xóa đi tất cả các bội của $2$. Bước 3, xóa đi tất cả các bội của $3$... Số đầu tiên còn lại sau mỗi bước là một số nguyên tố. Và mọi số nguyên tố đều có thể nhận được sau một số bước nào đó.

Không thỏa mãn với cách làm trên, người ta đặt câu hỏi: Có chăng một công thức cho phép nhận được tất cả các số nguyên tố?

Câu hỏi dường như rõ ràng, loại trừ một chi tiết là ta không biết thế nào là một *công thức*! Để tránh khó khăn này ta thử đặt câu hỏi khác đi một chút: Có chăng một hàm số mà mọi giá trị của nó đều là số nguyên tố và ngược lại mọi số nguyên tố đều là một giá trị của hàm số này? Vấn đề có vẻ đã rõ ràng hơn. Nhưng vì *hàm số* là một khái niệm rất rộng, dùng để chỉ mọi "phép tương ứng", nên ngay lập tức ta có câu trả lời tầm thường cho câu hỏi trên. Một hàm số $f$ như vậy được định nghĩa như sau: Nó xác định trên tập hợp các số nguyên dương, với $f(n)$ là số nguyên tố thứ $n$. Hiển nhiên là, câu trả lời này không giúp ích gì cho việc tìm hiểu các số nguyên tố.

Để vượt qua trở ngại này, ta cần nói rõ ta muốn tìm các hàm số *dễ tính toán*, càng sơ cấp càng tốt, cho phép biểu diễn các số nguyên tố. Một cách tự nhiên, trước hết người ta nghĩ tới các hàm đa thức với hệ số nguyên. Dễ dàng thấy rằng mọi nhị thức bậc nhất, không phải hằng số, với hệ số nguyên $l(x) = ax + b$ đều nhận một số vô hạn giá trị là các hợp số. Thực vậy, hãy chọn một số nguyên $k$ sao cho $ka + b > 1$. Khi đó:
$$l((ka + b)n + k) = a[(ka + b)n + k] + b = (ka + b)(na + 1)$$
là một hợp số với mọi $n$ mà $na + 1 > 1$.

Vì thế, trước tiên người ta xét các tam thức bậc hai với hệ số nguyên. Nếu một tam thức bậc hai có các giá trị là các số nguyên tố ứng với những giá trị nguyên của biến số thì nó không thể phân tích thành tích của 2 nhị thức bậc nhất với hệ số nguyên. Tam thức bậc hai đơn giản nhất có tính chất này là $g(x) = x^2 + 1$. Ta thấy $g(1) = 2$, $g(2) = 5$, $g(4) = 17$, $g(6) = 37$ là các số nguyên tố, nhưng $g(n)$ là hợp số nếu $n$ lẻ $> 1$. Tuy thế, người ta biết một kết quả nổi tiếng và khó, khẳng định rằng có vô số số nguyên tố có dạng $n^2 + 1$ với $n$ nguyên dương.

Tôi sắp giới thiệu một ví dụ cho thấy một bài toán cổ điển được xem xét thế nào trong toán học hiện đại. Câu chuyện bắt đầu từ thế kỷ 18, khi Euler tìm được đa thức $E(x) = x^2 + x + 41$ có tính chất đặc biệt là 40 giá trị "đầu tiên" của nó, ứng với $x = 0, 1, 2, \dots, 39$ đều là các số nguyên tố. Tuy nhiên, $E(40) = 41^2$. Ông cũng đã thông báo trong một thư gửi Bernoulli năm 1777 rằng, với $q = 2, 3, 5, 11, 17$ và $41$ thì $x^2 + x + q$ nhận các giá trị nguyên tố ứng với $x = 0, 1, \dots, q - 2$. Trước khi phát biểu định lý dưới đây, tôi khuyên các bạn đọc trẻ tuổi hãy đọc nó chỉ để thưởng thức cái âm nhạc của nó, và tuyệt nhiên chớ buồn nếu bạn không hiểu gì cả. Tôi xin tiết lộ với các bạn rằng tuyệt đại đa số các cử nhân toán học, kể cả những người theo học Đại số và lí thuyết số, đều chưa sẵn sàng để hiểu mệnh đề này. Đó là một định lí được Rabinovitch chứng minh năm 1912, khẳng định rằng: *Nếu $q$ là một số nguyên tố, thì đa thức $x^2 + x + q$ nhận các giá trị nguyên tố ứng với $x = 0, 1, \dots, q - 2$ nếu và chỉ nếu trường quadratic $\mathbb{Q}(\sqrt{1 - 4q})$ có số lớp bằng $1$.* Trên cơ sở đó người ta chứng minh được rằng tất cả các số nguyên tố $q$ có tính chất này đã được Euler chỉ ra trong thư gửi Bernoulli nói trên, tức là $q = 2, 3, 5, 11, 17$ hay $41$.

Thêm một lần nữa ta được thấy sức mạnh của trực giác và sức lao động tưởng như vụn vặt của Euler, người được coi là đã đặt nền móng cho Tôpô học với định lý: *"Trong mọi đa diện lồi, tổng của số mặt với số đỉnh trừ đi số cạnh luôn bằng $2$"*, người cũng đồng thời đặt nền móng cho Lí thuyết đồ thị với bài toán nổi tiếng về 7 cái cầu.

Dường như chúng ta bị dội một gáo nước lạnh khi biết kết quả sau:

*Nếu $f(x)$ là một đa thức khác hằng số, với hệ số nguyên, thì tồn tại một số vô hạn các số nguyên dương $n$ sao cho $|f(n)|$ là một hợp số.*

Mệnh đề này có thể chứng minh khá đơn giản như sau. Ta giả sử rằng có một số nguyên dương $n_0$ sao cho $|f(n_0)| = p$ là một số nguyên tố. (Nếu trái lại thì mệnh đề đúng một cách tầm thường.) Với mọi $m$, ta có $(n_0 + ph)^m = n_0^m + \text{một bội của } p$. Vì thế, $f(n_0 + ph) = f(n_0) + (\text{một bội của } p)$ cũng là một bội của $p$. Mặt khác, $\lim\limits_{x \to \infty} |f(x)| = \infty$, cho nên với $h$ đủ lớn thì $|f(n_0 + ph)| > p$. Khi đó $|f(n_0 + ph)|$ là một hợp số.

Mệnh đề trên cho thấy các đa thức một biến không thích hợp với mục đích của chúng ta. Ta lại tự hỏi: có chăng một đa thức $f(x_1, \dots, x_n)$ của các biến $x_1, \dots, x_n$ mà tất cả các giá trị của nó ứng với mọi giá trị nguyên không âm của $x_1, \dots, x_n$ đều là các số nguyên tố? Mong ước này lại bị chặn đứng bởi một kết quả mạnh, do Reiner chứng minh năm 1943, nói rằng: *Nếu $f(x_1, \dots, x_n)$ là một đa thức (ngay cả với hệ số phức) sao cho $|f(x_1, \dots, x_n)|$ là một số nguyên tố với mọi giá trị nguyên không âm của các biến $x_1, \dots, x_n$, thì $f$ phải là một hằng số.*

Vấn đề tưởng chừng như đã khép lại đối với các đa thức. Thế nhưng, điều kì lạ sẽ xảy ra nếu ta thay đổi cách nhìn một chút: Ta không đòi hỏi gì ở những giá trị âm hoặc bằng không của đa thức, mà chỉ đòi hỏi các giá trị dương của nó vét cạn tập hợp các số nguyên tố. Cụ thể là ta xét bài toán sau.

**Bài toán.** *Có chăng một đa thức nhiều biến với các hệ số nguyên, sao cho tập hợp các số nguyên tố trùng với tập hợp các giá trị dương của đa thức này, khi các biến nhận các giá trị nguyên không âm?*

Một đa thức như thế được gọi là *đa thức sản sinh số nguyên tố*.

Năm 1971, Matijasevic (bản in gốc viết Mitijasevic) đã chứng minh rằng tồn tại một đa thức như vậy. Kết quả này là một hệ luận bất ngờ của việc ông giải quyết được bài toán thứ 10 của Hilbert. Bài toán này đặt vấn đề tìm một thuật toán có thể áp dụng dùng để tìm nghiệm nguyên của mọi phương trình Diophante $P(x_1, \dots, x_n) = 0$, trong đó $P$ là một đa thức của các ẩn $x_1, \dots, x_n$ với hệ số nguyên. Một thuật toán như vậy nếu tồn tại đương nhiên có thể dùng để giải bài toán nổi tiếng do Fermat đề ra hơn 300 năm trước, dự đoán rằng phương trình $x^n + y^n = z^n$ không có nghiệm nguyên không tầm thường khi $n > 2$. Tuy nhiên, Matijasevic đã chứng minh cũng vào năm 1971 rằng không tồn tại một thuật toán như vậy. Theo tôi, kết quả này rất dễ thuyết phục mọi người. Bởi vì chỉ riêng dự đoán của Fermat cũng đã ngốn hết không biết bao nhiêu giấy mực của loài người trong suốt hơn ba thế kỷ qua. Mãi tới năm 1994, Wiles mới đưa ra được một chứng minh cho dự đoán Fermat mà cho tới nay người ta chưa tìm thấy sai sót trong chứng minh này.

Điều đáng ngạc nhiên là: Matijasevic đưa ra câu trả lời phủ định đối với bài toán thứ 10 của Hilbert, nhưng lại nhận được câu trả lời khẳng định cho bài toán về đa thức sản sinh số nguyên tố. Mặt khác, thoạt đầu ông chỉ khẳng định được sự tồn tại, mà không đưa ra được một đa thức cụ thể nào có tính sản sinh số nguyên tố. Năm năm sau, 1976, bốn nhà toán học Jones, Sato, Wada và Wiens đã lần đầu tiên chỉ ra được *tường minh* một đa thức sản sinh số nguyên tố có bậc $25$, với $26$ biến.

Người ta đã bỏ nhiều công sức nhằm hạ thấp số biến hoặc số bậc của đa thức sản sinh số nguyên tố. Nhưng có một quy luật nghiệt ngã là nếu số biến được giảm đi thì số bậc lại tăng lên và ngược lại. Cụ thể hơn, năm 1976, cũng bốn tác giả nêu trên chỉ ra rằng tồn tại một đa thức sản sinh số nguyên tố với số bậc bằng $5$ và số biến bằng $42$. Một năm sau, Matijasevic lại chứng minh rằng tồn tại một đa thức như vậy với số biến bằng $10$ và số bậc vào khoảng $16 \times 10^{44}$.

## Thay cho lời kết

Tôi muốn nói đôi điều về lý do đã khiến tôi viết bài này, mặc dù số nguyên tố không phải là đối tượng nghiên cứu của tôi.

Hai năm trước, tôi có dịp cùng làm việc với Giáo sư Paulo Ribenboim tại Trung tâm nghiên cứu toán học Barcelona. Ông là một người Canada gốc Brazil, cởi mở, bất thiệp, và là tác giả của hơn mười cuốn sách về lý thuyết số. Khi nghe tôi kể rằng người Việt Nam rất coi trọng toán học và học trò Việt Nam ham học toán, ở Việt Nam có một tờ báo toán học dành cho tuổi trẻ, ông đã hào phóng đề nghị tôi sử dụng một số tư liệu của cuốn sách ông đang viết dở để viết một bài cho các bạn trẻ Việt Nam.

Công việc bề bộn và những lo toan mưu sinh đã khiến tôi mãi tới nay mới thực hiện được lời hứa với Paulo. Tôi muốn nhân dịp này cảm ơn ông đã tạo điều kiện để tôi được trở lại với "Toán học và Tuổi trẻ", tờ báo mà gần 30 năm trước đã vừa là một người bạn tâm tình, vừa là người thầy đầu tiên của tôi.
