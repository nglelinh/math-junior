---
layout: thtt_article
title: "Chứng minh mới của bài toán bốn màu"
slug: "04-chung-minh-moi-cua-bai-toan-bon-mau"
section: "Bạn có biết?"
author: "Phan Thanh Quang (Theo Benoit Rittaud trong C'a M'intéresse số 4/2005)"
issue: 338
month: "08"
year: 2005
magazine_pages: "5"
pages: "5"
lang: vi
permalink: /thtt/338/04-chung-minh-moi-cua-bai-toan-bon-mau/
---

Bốn màu là đủ để tô một bản đồ địa lí sao cho hai nước kề nhau luôn mang hai màu khác nhau. Năm 1976, Kenneth Appel và Wolfgang Haken đã công bố phép chứng minh cho bài toán nổi tiếng gọi là *Bài toán bốn màu* vốn xuất hiện từ giữa thế kỉ XIX. Nay bài toán ấy lại được chứng minh một lần nữa bằng máy vi tính, do *Georges Gonthier* tại Viện nghiên cứu Microsoft ở Cambridge thực hiện với sự cộng tác của *Benjamin Werner*.

### Phải chăng chứng minh mới thay cho chứng minh cũ?

Trước hết cần hiểu rõ "chứng minh bằng máy vi tính" nghĩa là gì. Năm 1976, Appel và Haken sử dụng máy tính như một công cụ tính toán tốc độ cao để xử lí và tổ hợp hàng triệu phép tính mà con người không thể thực hiện bằng tay. Phép chứng minh mới của Gonthier lại sử dụng máy tính theo một cách khác: dùng ngay máy tính để *kiểm tra tính đúng đắn của chính phép chứng minh*, chứ không chỉ để chạy phép tính, nhờ đó bảo đảm không có sai sót trong lập luận.

### Vì sao cần một phép chứng minh mới?

Sai sót trong quá trình lập trình luôn là điều có thể xảy ra. Ở cấp độ phương pháp luận, rất khó đảm bảo tuyệt đối rằng các chương trình do Appel và Haken viết ra hoàn toàn khớp với thiết kế lí thuyết. Chứng minh của Gonthier khắc phục hạn chế này bằng cách dùng hệ thống kiểm tra chứng minh tự động mang tên **Coq** (*Con gà*). Toàn bộ phép chứng minh được viết thống nhất trong cùng một ngôn ngữ hình thức, tránh được tình trạng "nửa cổ điển, nửa tin học".

### "Định lí bốn màu" dùng để làm gì?

Khi Francis Guthrie đặt ra bài toán năm 1853, không ai nghĩ tới ứng dụng thực tiễn của nó. Thế nhưng định lí bốn màu đã góp phần thúc đẩy sự phát triển của khoa học máy tính, và ngược lại tin học cũng thúc đẩy toán học tiến xa hơn. Một ứng dụng hiện đại tiêu biểu nằm trong lĩnh vực truyền thông không dây: bài toán phân bổ tần số cho mạng điện thoại di động, nhằm chia một số lượng giới hạn các tần số cho những vùng phủ sóng kế cận nhau mà không gây nhiễu.
