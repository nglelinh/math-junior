---
layout: thtt_article
title: "Số 1, số 0 và sự nghi ngờ có lí"
slug: "01-so-1-so-0-va-su-nghi-ngo-co-li"
section: "Bìa 2"
author: "Quang Phan (Theo Hervé Poirier trong Science et Vie số 999)"
issue: 311
month: "05"
year: 2003
magazine_pages: "Bìa 2"
pages: "Bìa 2"
lang: vi
permalink: /thtt/311/01-so-1-so-0-va-su-nghi-ngo-co-li/
---

Từ hơn 50 năm nay, các nhà nghiên cứu Tin học chủ yếu dồn sức nghiên cứu làm sao tăng công suất của việc tính toán. Từ việc thử nghiệm hạt nhân đến thống kê tài chính, đều phải tính toán trên con số. Cuộc chạy đua tăng công suất tính toán không có hồi kết, mà càng ngày càng "cấp tập" hơn. Nhưng có tin được các con số do máy vi tính cung cấp không? Nói cách khác có thể tin cậy vào độ chính xác của các máy vi tính ở mức độ nào?

Đứng về phương diện toán học, điều đó là không thể được! Theo tiêu chuẩn quốc tế dùng trong các phép tính toán khoa học, mọi số thực đều được biểu diễn trong máy vi tính bởi một dãy $64$ số $0$ và $1$: số đầu tiên của $64$ bit đó chỉ dấu của số ($0$ chỉ số dương, $1$ chỉ số âm), $52$ số tiếp theo chỉ các chữ số tạo thành số đó, $11$ số còn lại chỉ vị trí của dấu phẩy. Máy vi tính chỉ có khả năng cho $2^{64}$ số (vào khoảng mười tỉ tỉ số). Mà các số thực thì nhiều vô hạn. Số $1,1$ chẳng hạn không tương ứng với một dãy hữu hạn bit nào. Nó chỉ có thể đưa vào máy vi tính bằng một giá trị gần đúng có thể biểu thị được qua $64$ bit.

Nhưng chính cái sự gần đúng đó đã dẫn đến thảm kịch. Thực vậy, đồng hồ số của dàn tên lửa Patriot của Mỹ trong chiến tranh vùng Vịnh 1991 đã đếm thời gian mà mỗi giây có sai số là một phần triệu giây non hơn. Cái sai số quỷ quái đó cứ dồn lại qua một trăm giờ, thành ra sai đến ba phần mười giây sớm hơn. Kết quả là ngày 25 tháng 2 năm 1991, ở Dharhan, Arập Xêut, vào lúc 20h45, tên lửa Patriot bắn hụt một tên lửa Scud của Irắc. Tên lửa của Irắc bắn trúng vào căn cứ của Mỹ. Kết quả: 28 chết, 98 bị thương. Quân đội Mỹ đã được phía Israel báo trước về những sai lầm trong tính toán trước đó hai tuần. Nhưng đến ngày 26 tháng 2 bảng điều chỉnh sai sót mới gửi đến Dharhan. Chậm mất một ngày...

Sai lầm đó là loại có thể tránh được. Nhưng không phải lúc nào cũng tránh được. Ví dụ nếu xét đến hành trình của các hành tinh, sự thay đổi của khí tượng, và những hiện tượng thiên nhiên khác mang quá nhiều thông số ban đầu, thay đổi quá nhanh và liên tục, thì các con số gần đúng do máy vi tính cung cấp khó có thể phản ánh đúng sự thực, nếu không nói là sai nhiều với sự thực. Tình hình sẽ còn tệ hại hơn nữa!

Ta đã biết phép nhân và phép cộng các số thực thỏa mãn luật kết hợp và phân phối:
$$(a \times b) \times c = a \times (b \times c)$$
$$(a + b) \times c = a \times c + b \times c$$

Nhưng qua phép tính gần đúng thì các kết quả ở 2 vế mỗi đẳng thức trên hầu hết không còn bằng nhau nữa! Thế mà vai trò của dấu ngoặc trong chương trình tin học rất quan trọng. François Colonna, nhà nghiên cứu tin học Pháp đã tính toán theo từng vế của các đẳng thức trên và cho biết: xuất phát từ những điều kiện ban đầu như nhau, các phương trình giống nhau, thế mà quỹ đạo của bốn hành tinh trên ba máy vi tính lại khác nhau! Thật là một sự kiện rất đáng buồn và nguy hiểm!

Vậy thì phải đánh giá độ tin cậy của các con số như thế nào? Ngoài độ không chính xác của các mô hình, các con số làm tròn cũng làm cho kết quả rất là ngẫu nhiên.

Dựa vào thời tiết của ngày hôm sau để đánh giá dự báo thời tiết của ngày hôm trước là việc làm có thể gọi là bình thường (nếu sai thì rút kinh nghiệm!). Nhưng đối với tên lửa hoặc tàu vũ trụ thì đâu có thể rút kinh nghiệm được nữa!

Giải pháp duy nhất là tăng số *bit* biểu thị cho số thực. François Colonna cho rằng *"có 70 cấp về độ lớn trong vũ trụ, từ cực nhỏ, đến cực lớn. Phải xác định số thực qua 70 chữ số trong cách viết thập phân, thì may ra mới tránh được sai sót trong các số gần đúng"*. Trong hệ nhị phân điều đó được biểu diễn bởi $256$ bit, là điều mà hiện nay, và chắc còn lâu nữa, máy vi tính chưa thể làm được.

Trong khi chờ đợi thì sự cải tiến các mô hình số, và sự phân tích đúng đắn các kết quả bằng số do máy vi tính cung cấp là cách duy nhất giúp chúng ta tiếp cận chân lí khoa học.

*QUANG PHAN*  
*(Theo Hervé Poirier trong Science et Vie số 999)*
