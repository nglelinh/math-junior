---
layout: thtt_article
title: "Toán học trong công tác tổ chức một hệ thống"
slug: "07-toan-hoc-to-chuc-he-thong"
section: "Toán học và đời sống"
author: "Phan Đức Thành"
issue: 103
month: "7-8"
year: 1978
magazine_pages: "13–14"
lang: vi
permalink: /thtt/103/07-toan-hoc-to-chuc-he-thong/
---

Trong nhiều lĩnh vực của khoa học kỹ thuật, trong đời sống hàng ngày cũng như trong các hoạt động xã hội, có một vấn đề được đặt ra rất tự nhiên nhưng rất quan trọng và thiết thực là: *có cách gì để xây dựng được một hệ thống nhiều phần tử làm việc tốt được cấu thành từ những phần tử riêng lẻ làm việc chưa thật tốt.*

Chẳng hạn, trong kỹ thuật: nên liên kết nhiều linh kiện riêng lẻ như thế nào để có một hệ thống thiết bị có độ tin cậy cao. Trong công tác tổ chức và quản lý của các đơn vị: nên tổ chức bộ máy của đơn vị như thế nào để có khả năng làm việc cao, mặc dầu những bộ phận cấu thành có khả năng nhất định.

Qua nghiên cứu ở bộ não con người, người ta có nhận xét rằng mặc dầu các yếu tố của não có mức bảo đảm tin cậy thấp nhưng toàn bộ não lại có những quyết định tốt cho hoạt động của con người.

Sự phân tích sơ bộ sau đây về mặt toán học cho ta hình dung được câu trả lời vấn đề đã đặt ra.

Trước hết ta hiểu *độ tin cậy* của một phần tử (ký hiệu là $p$) là số đo khả năng khách quan để phần tử đó hoạt động tốt (không có sự cố xảy ra) trong một khoảng thời gian nhất định.

Chẳng hạn một phần tử (linh kiện, bộ phận...) nào đó có độ tin cậy $p = 0{,}90$ có nghĩa là khả năng để phần tử đó thực hiện đúng chức năng của mình đã được quy định là $90\%$.

Cũng tương tự, ta hiểu độ tin cậy của hệ thống nhiều phần tử liên kết với nhau là số đo khả năng khách quan để hệ thống đó hoạt động tốt. Ta ký hiệu là $P$.

Một phần tử tuyệt đối tin cậy (chẳng hạn: linh kiện hoạt động tương đối tốt, bộ phận hoàn thành xuất sắc nhiệm vụ được giao...) có độ tin cậy $p = 1$.

Một phần tử hoàn toàn không tin cậy (hoàn toàn không làm việc được) có độ tin cậy $p = 0$.

Trừ hai trường hợp tầm thường trên, ta có $0 < p < 1$.

Số $q = 1 - p$ được gọi là *độ không tin cậy* của phần tử.

Bây giờ ta hãy xét bài toán sau đây: cho độ tin cậy của từng phần tử. Hãy xác định độ tin cậy của toàn hệ thống. Câu trả lời còn phụ thuộc vào cách liên kết các phần tử.

## Trường hợp liên kết nối tiếp

Ta xét một hệ thống gồm $n$ phần tử liên kết nối tiếp. Trong trường hợp này điều kiện để hệ thống hoạt động tốt là mọi phần tử đều hoạt động tốt.

Gọi $p_1, p_2, \dots, p_n$ là độ tin cậy của phần tử thứ $1, 2, \dots, n$. Khi đó độ tin cậy của toàn hệ thống là:

$$P = p_1 p_2 \dots p_n. \tag{1}$$

Nếu bỏ qua hai trường hợp tầm thường (mọi $p_i = 1$ và mọi $p_i = 0$) ta đi đến:

**ĐỊNH LÝ 1.** *Độ tin cậy của hệ thống giảm khi số phần tử liên kết nối tiếp tăng.*

Gọi $p$ là trung bình nhân của các số $p_1, p_2, \dots, p_n$ ($0 < p < 1$), ta có:

$$P = p^n,$$

tức là độ tin cậy của hệ thống giảm theo cấp số nhân khi số phần tử liên kết nối tiếp tăng lên.

Quan niệm cho rằng trong một hệ thống gồm nhiều phần tử liên kết nối tiếp, độ tin cậy của hệ thống giảm nhanh khi số phần tử tăng là một định luật cơ bản của lý thuyết độ tin cậy của các hệ thống.

### Một số ứng dụng của định lý 1

- Trong các thiết bị điện hay các thiết bị cơ học: nếu số phần tử liên kết nối tiếp tăng thì độ tin cậy của hệ giảm.
- Trong lôgích: một chuỗi dài các phán đoán (không tuyệt đối tin cậy) sẽ có độ tin cậy nhỏ.
- Trong nông nghiệp: việc xóa bỏ cấp quản lý trung gian ở đội sản xuất là có cơ sở khoa học.
- Để các chỉ thị, nghị quyết của cấp trên triển khai nhanh chóng đến cơ sở, không nên phổ biến các chỉ thị, nghị quyết qua một chuỗi quá dài các tổ chức trung gian.
- Hiện nay một số hợp tác xã người ta dùng mạng lưới điện thoại để thông báo công việc, giúp cho các lệnh điều khiển từ ban chủ nhiệm hợp tác xã đến các đội sản xuất được phát đi nhanh chóng và ít bị sai lạc.

Nảy ra một vấn đề: có phương pháp nào để nâng cao độ tin cậy của một hệ thống mà không phải giảm bớt số phần tử mắc nối tiếp hay không?

Sinh vật học đã gợi ra ý nghĩ cho rằng tồn tại một phương pháp như vậy. Chính những chức năng sống của các cơ thể (đặc biệt là hoạt động của hệ thần kinh trung ương) có nét nổi bật là chúng có độ tin cậy cao mặc dầu chúng bao gồm một số rất lớn các phần tử liên kết nối tiếp. Vào năm 1952 một trong những nhà toán học nổi tiếng là Vôn-Nôiman (John von Neumann) đã chỉ ra được cách xây dựng những hệ thống có độ tin cậy cao tùy ý từ những phần tử kém tin cậy. Nó dựa trên việc đưa vào hệ thống một số thích đáng các phần tử dự phòng mắc song song.

## Trường hợp liên kết song song có tính chất dự phòng

Ta hãy xét một hệ thống gồm $m$ phần tử giống nhau được mắc song song có tính chất dự phòng. Giả sử độ tin cậy của mỗi phần tử riêng biệt là $p_1, p_2, \dots, p_m$. Khi đó độ tin cậy của toàn hệ thống bằng:

$$P = 1 - (1 - p_1)(1 - p_2)\dots(1 - p_m). \tag{2}$$

Trừ hai trường hợp tầm thường khi mọi $p_i = 1$ hay mọi $p_i = 0$ ta đi đến:

**ĐỊNH LÝ 2.** *Độ tin cậy của hệ thống tăng lên khi số phần tử liên kết song song có tính chất dự phòng tăng lên.*

Gọi $q$ là trung bình nhân của các chỉ số không tin cậy của các phần tử ($0 < q < 1$), ta có

$$P = 1 - q^m,$$

tức là: độ không tin cậy của hệ thống giảm theo cấp số nhân khi $m$ tăng, còn độ tin cậy của hệ tăng.

## Trường hợp liên kết hỗn hợp

Ta xét hệ thống $n$ phần tử liên kết nối tiếp và mỗi phần tử được lặp lại $m$ lần bằng cách liên kết song song có tính chất dự phòng. Gọi $p$ là độ tin cậy trung bình của một phần tử trong toàn hệ thống. Sử dụng các công thức $(1)$ và $(2)$ ta có độ tin cậy của toàn hệ thống liên kết hỗn hợp là:

$$P = \left[1 - (1 - p)^m\right]^n.$$

**Thí dụ.** Độ tin cậy $P$ ứng với các giá trị $m$ và $n$ khác nhau với $p = 0{,}90$ theo công thức trên được cho bởi bảng sau đây:

| $m \setminus n$ | $1$ | $3$ | $20$ | $100$ |
| :---: | :---: | :---: | :---: | :---: |
| $1$ | $0{,}90$ | $0{,}73$ | $0{,}12$ | $0{,}000027$ |
| $2$ | $0{,}99$ | $0{,}97$ | $0{,}81$ | $0{,}36$ |
| $3$ | $0{,}999$ | $0{,}997$ | $0{,}98$ | $0{,}90$ |

Qua bảng trên ta nhận thấy rằng việc thiết lập các phần tử có tính chất dự phòng trong các khâu riêng biệt gồm nhiều phần tử liên kết nối tiếp làm cho độ tin cậy của toàn bộ hệ thống tăng lên rất nhanh.

### Một số ứng dụng của định lý 2

«Nguyên tắc kiến thiết» dùng để xây dựng các hệ thống có độ tin cậy cao từ những phần tử kém tin cậy có một vai trò rất to lớn trong thực tiễn. Nó được sử dụng rộng rãi trong các quá trình xã hội nói chung, đặc biệt trong các quá trình kinh tế nói riêng.

- Việc có «thêm» các phần tử dự phòng là nét đặc trưng cho cuộc sống của các cơ thể con người và động vật. Trong từng cơ thể, số phần tử dự phòng càng lớn sẽ đảm bảo cho sự sinh tồn và sự hoạt động của nó có độ tin cậy cao. Sự đối xứng của cấu trúc giải phẫu động vật và người là một sự dự phòng như vậy ($2$ con mắt, $2$ lá phổi, $2$ thận, $2$ bán cầu đại não...). Thật đáng tiếc là con người chỉ có một trái tim! Đó là nguồn gốc làm cho cơ thể con người kém tin cậy hẳn đi.
- «Nguyên tắc kiến thiết» cũng được thể hiện rất rõ trong việc phân tích các quá trình kinh tế và trong việc điều khiển các quá trình đó. Mọi quá trình sản xuất diễn ra trên dây chuyền sản xuất của xí nghiệp là một thí dụ điển hình về hệ thống nhiều phần tử liên kết nối tiếp. Độ tin cậy của toàn bộ quá trình sản xuất sẽ rất bé nếu dây chuyền hợp tác quá dài. Tuy nhiên có thể nâng cao độ tin cậy của quá trình sản xuất lên một mức cao tùy ý bằng cách đưa vào những phần tử dự phòng. Những phần tử dự phòng như vậy chính là:
  - Các nguyên liệu dự trữ;
  - Các chi tiết, phụ tùng thay thế;
  - Các thành phẩm dự phòng;
  - Công suất thiết bị dự phòng; v.v...
