%% my_kmeans
function [Final_label, my_CP] = my_kmeans_202210796(setdata, grp, class)

my_CP = setdata(1:grp,:); 

my_label = [];

for kk=1:1:length(setdata)
    tmp_set = setdata(kk,:);

    udist = zeros(grp, 1);
    for jj=1:1:grp
        udist(jj,1) = norm(tmp_set - my_CP(jj, :));
    end

    [sv, si] = sort(udist, 'ascend');

    my_label(kk,1) = class(si(1));
end

Final_label = [];
chk = 1;
loop = 0;

while(chk)
    loop = loop + 1;
    loop
    for kk=1:1:grp
        idx = find(my_label == class(kk));
        tmp_data = setdata(idx,:);

        my_CP(kk,:) = mean(tmp_data);       
    end

    my_label_new = [];
    for kk=1:1:length(setdata)
        tmp_set = setdata(kk,:);

        udist = zeros(grp, 1);
        for jj=1:1:grp
            udist(jj,1) = norm(tmp_set - my_CP(jj, :));
        end

        [sv, si] = sort(udist, 'ascend');

        my_label_new(kk,1) = class(si(1));
    end

    idx = find(my_label_new ~= my_label);

    if length(idx) == 0
        chk = 0;
        Final_label = my_label_new;
        break;
    else
        my_label = my_label_new;
    end
end

end