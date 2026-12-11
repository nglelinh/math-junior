---
layout: thtt_article
title: "Mã khóa bí mật và những chữ số"
slug: "09-ma-khoa-bi-mat-va-nhung-chu-so"
section: "Toán học và Đời sống"
author: "Vũ Hữu Bình (GV trường THCS Trưng Vương, Hà Nội)"
issue: 275
month: "05"
year: 2000
magazine_pages: "10–11"
pages: "10–11"
lang: vi
permalink: /thtt/275/09-ma-khoa-bi-mat-va-nhung-chu-so/
---

## Hồi thứ nhất

*Kín như bưng, Morgant giấu mẫu tăng,*  
*Bỏ thuốc ngủ, Hary tìm két sắt*

Hồi đó, chiến tranh giữa Đức và liên quân Anh – Pháp đang diễn ra ác liệt trong thế chiến thứ nhất (1914–1918). Người Đức nhận được mật báo rằng tướng Pháp Morgant đang có trong tay mẫu thiết kế xe tăng loại mới nhất sắp chế tạo. Họ đã chỉ thị cho một nữ điệp viên của mình ở Paris là Mata Hary phải lấy bằng được bản thiết kế đó.

Chẳng bao lâu, tướng Morgant góa vợ đã bị chinh phục bởi tài và sắc của Hary. Tuy nhiên Morgant là người hết sức kín đáo nên Hary rất lâu không thu thập được tin tức gì. Nhưng rồi cơ hội cũng đã đến với Hary: cô được Morgant mời đến nhà ở, và «bà chủ» đương nhiên có thể tự do đi lại trong nhà viên tướng Pháp. Nhờ thế cô đã phát hiện ra trong phòng làm việc của Morgant, sau bức tranh sơn dầu có một két sắt ngầm.

## Hồi thứ hai

*Thiếu mã khóa, két sắt sao mở được?*  
*Giàu trí khôn, mã giải ắt tìm ra.*

Khóa của két sắt gồm $6$ phím số, mỗi phím có $1$ chữ số được lấy từ $0$ đến $9$.

Hary quyết định mạo hiểm: Trong một bữa ăn tối, cô bỏ thuốc ngủ vào ly rượu của tướng Morgant. Cô lục ví ông ta nhưng không thấy mã khóa. Hary đi đến chỗ két sắt và thấy mã số đang là $000000$. Để dò tìm mã giải Hary lần lượt bấm phím từ số $000001$ đến số $000259$ nhưng vẫn không mở được két sắt. Sốt ruột, cô bèn gọi điện cho một nhà toán học quen biết để nhờ giải hộ một «bài toán thú vị»: *Cần bao nhiêu thời gian (tính theo giờ phút) để kiểm tra các mã số từ $000001$ đến $999999$ với giả thiết rằng thời gian trung bình để kiểm tra mỗi mã số là $1$ giây?*

Sau khi nghe trả lời, Hary biết rằng không thể đủ thời gian để dò ra mã giải mà phải tìm cách khác. Đột nhiên cô nhớ lại có lần Morgant phàn nàn với bạn bè rằng trí nhớ của ông ta ngày một sa sút. Vậy thì để nhớ được mã số, chắc chắn Morgant phải mang theo mã giải bên mình. Cô lục túi áo của Morgant lần nữa, và chợt phát hiện ra chiếc đồng hồ quả quýt đã chết, kim đồng hồ chỉ $9$ giờ $35$ phút $15$ giây. Cô thử bấm số $093515$. Khóa két sắt vẫn không nhúc nhích. Chợt nghĩ ra $9$ giờ tối là $21$ giờ, cô bấm số $213515$, khóa két bật mở. Cuốn phim chụp bản thiết kế mẫu xe tăng mới nhất của liên quân Anh – Pháp được gửi về Berlin. Nhờ thế mà người Đức đã chế ra loại súng chống tăng hữu hiệu và đã đánh tan liên quân Anh – Pháp khi họ tấn công Đức bằng loại xe tăng mới này.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/275/figures/ma-khoa-ket-sat.svg' | relative_url }}" alt="Két sắt với mã khóa 6 chữ số 213515">
</figure>

Các bạn hãy thử giải các bài toán xuất hiện từ câu chuyện trên:

**Bài toán 1.** *Có tất cả bao nhiêu số trong một khóa số gồm $6$ chữ số?*

**Bài toán 2.** *Nhà toán học nói trên sẽ trả lời như thế nào?*

**Bài toán 3.** *Cô Hary cần bao nhiêu thời gian (tính theo giờ phút) để kiểm tra các mã số từ $000001$ đến $213515$ cũng với giả thiết như trên?*

## Giải đáp và lời bình

*Giải bài 1.* Có $1\,000\,000$ số trong một khóa số gồm $6$ chữ số (từ $000000$ đến $999999$).

*Giải bài 2.* Cần $999\,999\text{ giây} = 277\text{ giờ } 46\text{ phút } 39\text{ giây}$.

*Giải bài 3.* Cần $213\,515\text{ giây} = 59\text{ giờ } 18\text{ phút } 35\text{ giây}$.

*Lời bình.* Gọi điện từ nhà tướng Morgant để hỏi về «một bài toán mở khóa», thật quá ư mạo hiểm, may mà Hary không bị bại lộ. Thế mới biết thời gian đếm các số tự nhiên từ $1$ đến $999\,999$ không nhanh như ta tưởng. Một điệp viên thông minh có thể bị thất bại chỉ vì không dự đoán được kết quả của một bài toán số học đơn giản.

Đọc đề bài toán có thể một vài người nói ngay rằng để chuyển qua $n$ số thì cần $n$ lần bấm phím, tuy nhiên thực tế không đơn giản như vậy. Nếu chuyển từ số $19$ sang $20$ thì cần $2$ lần bấm phím, nếu chuyển từ số $099$ sang $100$ thì cần $3$ lần bấm phím. Vì thế xuất hiện *bài toán chuyển chữ số tối ưu* khó hơn nhiều:

*Tìm số lần bấm phím ít nhất để chuyển qua được $n$ số tự nhiên liên tiếp từ $1$ đến $n$ viết trong hệ thập phân?*

**Bài toán 4.** *Cần ít nhất bao nhiêu lần bấm phím để kiểm tra được tất cả các mã số từ $000001$ đến $999999$?*

*Giải bài 4.* Ta coi như mỗi lần bấm phím thì được một số mới ($6$ chữ số) không lặp lại số cũ. Từ số $000000$ đến số $999999$ có tất cả $10^6$ số. Trước hết ta xét việc bấm phím để xuất hiện cả chữ số $0$. Gọi $6$ phím số từ trái sang phải là $A, B, C, D, E, F$. Ở phím $A$ cần $10$ lần bấm phím. Mỗi chữ số ở phím $A$ ứng với $10$ chữ số ở phím $B$ nên cần $10^2$ lần bấm phím $B$. Lập luận tương tự thì cần $10^3$ lần bấm phím $C$, cần $10^4$ lần bấm phím $D$, cần $10^5$ lần bấm phím $E$ và $10^6$ lần bấm phím $F$. Như vậy nếu không kể $6$ lần bấm phím làm xuất hiện các chữ số $0$ đầu tiên thì số lần bấm ít nhất để chuyển qua $999\,999$ số là:
$$10 + 10^2 + 10^3 + 10^4 + 10^5 + 10^6 - 6 = 1 + 10 + 10^2 + 10^3 + 10^4 + 10^5 + 10^6 - 7$$
$$= \frac{10^7 - 1}{10 - 1} - 7 = 1\,111\,111 - 7 = 1\,111\,104 \text{ lần.}$$

**Bài toán 5.** *Cần ít nhất bao nhiêu thời gian (tính theo giờ phút) để kiểm tra được tất cả các mã số từ $000001$ đến $999999$ với giả thiết rằng thời gian bấm $1$ phím là $1$ giây.*

*Giải bài 5.* Thời gian ít nhất để bấm phím kiểm tra $999\,999$ số là:
$$1\,111\,104\text{ giây} = 308\text{ giờ } 38\text{ phút } 24\text{ giây.}$$

> **Đón đọc tạp chí TH&TT số 276:** Một tháng nữa là thời điểm nóng của các bạn chuẩn bị thi vào đại học, tạp chí giới thiệu Đề thi tuyển sinh và đáp án môn toán của trường ĐH Kiến trúc Hà Nội năm 1999 cùng hai vấn đề thú vị: *Vài ứng dụng của nguyên hàm và tích phân*; *Viết phương trình parabol bằng phương pháp chùm*. Các bạn chuẩn bị thi vào các lớp 10 chuyên Toán sẽ được tiếp xúc với Đề thi tuyển sinh của Khối Chuyên Toán – Tin, trường ĐHKHTN, ĐHQG Hà Nội năm 1999, cùng *Thể lệ Cuộc thi Vui hè 2000*. — *TH&TT*
