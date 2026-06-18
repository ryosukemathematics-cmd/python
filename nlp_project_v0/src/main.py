from my_library import load_input_data as input_loader
from my_library import load_dictionary as dictionary_loader

from my_library import count_statistics as counter 
from my_library import predict_polarity as predictor

from my_library import manage_output as output_manager

sentence_arrays = input_loader.load("data/processed_data_v1.txt")

d1 = dictionary_loader.load("data/dictionary1.txt")
d2 = dictionary_loader.load("data/dictionary2.txt")

result = []
for i in range(len(sentence_arrays)):
    sentence = sentence_arrays[i]
    count_statistics = counter.count(d1,d2,sentence)
    result.append( predictor.predict(count_statistics) )

output_manager.output(sentence_arrays, result)

